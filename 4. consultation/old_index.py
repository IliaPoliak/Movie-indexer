# The old search from the indexer (TF-IDF over inverted_index.json),
# copied here without Spark so both indexes can be compared in one app.
import json
import math
import re
from collections import defaultdict
from pathlib import Path


def load_old_index(filename):
    saved = json.loads(Path(filename).read_text(encoding="utf-8"))
    return saved["inverted_index"], saved["document_frequencies"]


def tokenize(text):
    """Lowercase text and extract words, including Unicode characters."""
    return re.findall(r"[^\W_]+", text.lower(), flags=re.UNICODE)


def standard_idf(term, total_documents, document_frequencies):
    df = document_frequencies.get(term, 0)
    if df == 0:
        return 0.0
    return math.log(total_documents / df)


def smoothed_idf(term, total_documents, document_frequencies):
    df = document_frequencies.get(term, 0)
    return math.log((total_documents + 1) / (df + 1)) + 1


def search(query, movies, inverted_index, document_frequencies, method="standard"):
    """Rank matching movies using TF-IDF. Returns [(movie, score), ...]."""
    query_terms = tokenize(query)
    if not query_terms:
        return []

    idf_function = standard_idf if method == "standard" else smoothed_idf
    scores = defaultdict(float)

    for term in set(query_terms):
        idf = idf_function(term, len(movies), document_frequencies)
        for doc_id, frequency in inverted_index.get(term, {}).items():
            scores[int(doc_id)] += (1 + math.log(frequency)) * idf

    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    return [(movies[doc_id], score) for doc_id, score in ranked]
