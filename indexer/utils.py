import ast
import csv
import json
import math
import re
from collections import Counter, defaultdict
from pyspark.sql import SparkSession, functions as F


from config import TEXT_FIELDS, STRUCTURED_FIELDS


# ╻  ┏━┓┏━┓╺┳┓   ┏┳┓┏━┓╻ ╻╻┏━╸┏━┓
# ┃  ┃ ┃┣━┫ ┃┃   ┃┃┃┃ ┃┃┏┛┃┣╸ ┗━┓
# ┗━╸┗━┛╹ ╹╺┻┛   ╹ ╹┗━┛┗┛ ╹┗━╸┗━┛
def load_movies(filename):
    print(f"Loading movies from {filename} ...")

    movies = []

    with open(filename, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            for field in STRUCTURED_FIELDS:
                row[field] = parse_structured(row.get(field, ""))

            movies.append(row)

            if len(movies) % 1000 == 0:
                print(f"Loaded {len(movies)} / 10000 movies") 

    print(f"Loaded movies from {filename}")

    return movies


# ╻  ┏━┓┏━┓╺┳┓   ┏┳┓┏━┓╻ ╻╻┏━╸┏━┓   ┏━┓┏━┓┏━┓┏━┓╻┏ 
# ┃  ┃ ┃┣━┫ ┃┃   ┃┃┃┃ ┃┃┏┛┃┣╸ ┗━┓   ┗━┓┣━┛┣━┫┣┳┛┣┻┓
# ┗━╸┗━┛╹ ╹╺┻┛   ╹ ╹┗━┛┗┛ ╹┗━╸┗━┛   ┗━┛╹  ╹ ╹╹┗╸╹ ╹
def load_movies_spark(spark, filename):
    df = (
        spark.read
        .option("header", True)
        .option("multiLine", True)
        .option("quote", '"')
        .option("escape", '"')
        .option("encoding", "UTF-8")
        .csv(filename)
    )
    df = df.toDF(*[c.lstrip("\ufeff") for c in df.columns])

    def parse_item(item):
        doc_id, row = item
        movie = row.asDict()
        for field in STRUCTURED_FIELDS:
            movie[field] = parse_structured(movie.get(field) or "")
        return (doc_id, movie)

    return (
        df.rdd
        .zipWithIndex()                              # (row, idx) in file order
        .map(lambda p: (p[1], p[0]))                 # (doc_id, row)
        .repartition(spark.sparkContext.defaultParallelism)  # spread the parsing
        .map(parse_item)
    )


# ┏━┓┏━┓┏━┓┏━┓┏━╸   ┏━┓╺┳╸┏━┓╻ ╻┏━╸╺┳╸╻ ╻┏━┓┏━╸╺┳┓
# ┣━┛┣━┫┣┳┛┗━┓┣╸    ┗━┓ ┃ ┣┳┛┃ ┃┃   ┃ ┃ ┃┣┳┛┣╸  ┃┃
# ╹  ╹ ╹╹┗╸┗━┛┗━╸   ┗━┛ ╹ ╹┗╸┗━┛┗━╸ ╹ ┗━┛╹┗╸┗━╸╺┻┛
def parse_structured(value):
    """
    Parse list/dict values stored as Python literals or JSON.
    Remove ids from indexed data
    """
    if not value:
        return []

    result = ast.literal_eval(value)

    if all(isinstance(item, dict) for item in result):
        for i, item in enumerate(result):
            result[i] = {
                "name": item["name"],
                "role": item["role"]
            }
    
    return result


# ┏┓ ╻ ╻╻╻  ╺┳┓   ╻┏┓╻╺┳┓┏━╸╻ ╻
# ┣┻┓┃ ┃┃┃   ┃┃   ┃┃┗┫ ┃┃┣╸ ┏╋┛
# ┗━┛┗━┛╹┗━╸╺┻┛   ╹╹ ╹╺┻┛┗━╸╹ ╹
def build_index(movies):
    """
    Build an inverted index:
    term -> document ID -> term frequency.
    """
    print()
    print(f"Building index...")

    inverted_index = defaultdict(dict)
    document_frequencies = Counter()
    document_lengths = {}

    for doc_id, movie in enumerate(movies):
        text_parts = []

        for field in TEXT_FIELDS:
            text_parts.append(extract_text(movie.get(field, "")))

        tokens = tokenize(" ".join(text_parts))
        term_frequencies = Counter(tokens)

        document_lengths[str(doc_id)] = len(tokens)

        for term, frequency in term_frequencies.items():
            inverted_index[term][str(doc_id)] = frequency
            document_frequencies[term] += 1

        if (doc_id+1) % 1000 == 0:
            print(f"Indexed movie: {doc_id+1} / 10000")

    print(f"Finished building index")

    return (
        dict(inverted_index),
        dict(document_frequencies),
        document_lengths,
    )


# ┏┓ ╻ ╻╻╻  ╺┳┓   ╻┏┓╻╺┳┓┏━╸╻ ╻   ┏━┓┏━┓┏━┓┏━┓╻┏ 
# ┣┻┓┃ ┃┃┃   ┃┃   ┃┃┗┫ ┃┃┣╸ ┏╋┛   ┗━┓┣━┛┣━┫┣┳┛┣┻┓
# ┗━┛┗━┛╹┗━╸╺┻┛   ╹╹ ╹╺┻┛┗━╸╹ ╹   ┗━┛╹  ╹ ╹╹┗╸╹ ╹
def build_index_spark(movies_rdd):
    def doc_to_postings(item):
        doc_id, movie = item
        text = " ".join(extract_text(movie.get(f, "")) for f in TEXT_FIELDS)
        counts = Counter(tokenize(text))
        return [(term, (doc_id, freq)) for term, freq in counts.items()]

    # (term, (doc_id, tf)): each pair appears once, so no reduce is needed
    tf = movies_rdd.flatMap(doc_to_postings).cache()

    doc_lengths = (
        tf.map(lambda x: (x[1][0], x[1][1]))
          .reduceByKey(lambda a, b: a + b)
          .collectAsMap()
    )

    postings = (
        tf.groupByKey()
          .mapValues(lambda v: {str(d): f for d, f in v})
          .collectAsMap()
    )

    # df is just the number of docs in each postings list, so no third job
    doc_freqs = {t: len(p) for t, p in postings.items()}

    tf.unpersist()
    return postings, doc_freqs, {str(k): v for k, v in doc_lengths.items()}


# ╺┳╸┏━┓╻┏ ┏━╸┏┓╻╻╺━┓┏━╸
#  ┃ ┃ ┃┣┻┓┣╸ ┃┗┫┃┏━┛┣╸ 
#  ╹ ┗━┛╹ ╹┗━╸╹ ╹╹┗━╸┗━╸
def tokenize(text):
    """Lowercase text and extract words, including Unicode characters."""
    return re.findall(r"[^\W_]+", text.lower(), flags=re.UNICODE)


# ┏━╸╻ ╻╺┳╸┏━┓┏━┓┏━╸╺┳╸   ╺┳╸┏━╸╻ ╻╺┳╸
# ┣╸ ┏╋┛ ┃ ┣┳┛┣━┫┃   ┃     ┃ ┣╸ ┏╋┛ ┃ 
# ┗━╸╹ ╹ ╹ ╹┗╸╹ ╹┗━╸ ╹     ╹ ┗━╸╹ ╹ ╹ 
def extract_text(value):
    """Convert nested lists and dictionaries into searchable text."""
    if isinstance(value, dict):
        return " ".join(extract_text(v) for v in value.values())

    if isinstance(value, (list, tuple)):
        return " ".join(extract_text(item) for item in value)

    if value is None:
        return ""

    return str(value)


# ┏━┓╺┳╸┏━┓┏┓╻╺┳┓┏━┓┏━┓╺┳┓   ╻╺┳┓┏━╸
# ┗━┓ ┃ ┣━┫┃┗┫ ┃┃┣━┫┣┳┛ ┃┃   ┃ ┃┃┣╸ 
# ┗━┛ ╹ ╹ ╹╹ ╹╺┻┛╹ ╹╹┗╸╺┻┛   ╹╺┻┛╹  
def standard_idf(term, total_documents, document_frequencies): # IDF method 1: Standard inverse document frequency
    
    df = document_frequencies.get(term, 0) # number of documents contaning the term

    if df == 0:
        return 0.0

    return math.log(total_documents / df)


# ┏━┓┏┳┓┏━┓┏━┓╺┳╸╻ ╻┏━╸╺┳┓   ╻╺┳┓┏━╸
# ┗━┓┃┃┃┃ ┃┃ ┃ ┃ ┣━┫┣╸  ┃┃   ┃ ┃┃┣╸ 
# ┗━┛╹ ╹┗━┛┗━┛ ╹ ╹ ╹┗━╸╺┻┛   ╹╺┻┛╹  
def smoothed_idf(term, total_documents, document_frequencies): # IDF method 2: Smoothed inverse document frequency
  
    df = document_frequencies.get(term, 0) # number of documents contaning the term

    return math.log(
        (total_documents + 1) / (df + 1)
    ) + 1


# ┏━┓┏━╸┏━┓┏━┓┏━╸╻ ╻
# ┗━┓┣╸ ┣━┫┣┳┛┃  ┣━┫
# ┗━┛┗━╸╹ ╹╹┗╸┗━╸╹ ╹
def search(query, movies, inverted_index, document_frequencies, method):
    """Rank matching movies using TF-IDF."""
    query_terms = tokenize(query)

    if not query_terms:
        return []

    total_documents = len(movies)

    if method == "standard":
        idf_function = standard_idf
    elif method == "smoothed":
        idf_function = smoothed_idf
    else:
        raise ValueError("Method must be 'standard' or 'smoothed'.")

    scores = defaultdict(float)

    # Score documents using query-term frequency and IDF.
    for term in set(query_terms):
        postings = inverted_index.get(term, {})

        idf = idf_function(
            term,
            total_documents,
            document_frequencies,
        )

        for doc_id, frequency in postings.items():
            tf = 1 + math.log(frequency)
            scores[int(doc_id)] += tf * idf

    
    ranked_results = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    # in progress, assuming popularity in result sorting
    '''
    ranked_results = []

    for doc_id, relevance_score in scores.items():
        movie = movies[doc_id]

        try:
            rating_count = max(
                0, int(movie.get("num_of_ratings", 0) or 0)
            )
        except (ValueError, TypeError):
            rating_count = 0

        popularity_score = math.log(rating_count) # math.log1p(rating_count)

        final_score = relevance_score + (
            1 * popularity_score
        )

        ranked_results.append((doc_id, final_score))

    ranked_results.sort(key=lambda item: item[1], reverse=True)
    '''
    
    return [
        (movies[doc_id], score)
        for doc_id, score in ranked_results
    ]
