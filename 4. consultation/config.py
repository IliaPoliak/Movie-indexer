DATA_FILE = "../wiki_dump/movies_enriched.csv"      # movies + joined wiki columns
OLD_INDEX_FILE = "../indexer/inverted_index.json"   # old TF-IDF index, for comparison
INDEX_DIR = "lucene_index"                          # new PyLucene index

RESULTS = 10  # results shown per index

# Text fields in the Lucene index -> boost used when the query names no field.
# A match in the title says more than a match in a long plot, so it scores higher.
TEXT_FIELDS = {
    "title": 3.0,
    "director": 2.0,
    "cast": 1.5,
    "character": 1.0,
    "genres": 1.0,
    "description": 1.0,
    "plot": 1.0,
    "categories": 0.5,
    "crew": 0.5,
    "company": 0.5,
    "based_on": 0.5,
    "country": 0.5,
    "language": 0.5,
}

# Long English text: these get EnglishAnalyzer (stemming + stop words).
# Names and titles keep StandardAnalyzer, so "Holland" is not stemmed.
ENGLISH_FIELDS = {"description", "plot", "categories"}

# Numeric fields for range queries, e.g. year:[1990 TO 1999] or rating:>=80
INT_FIELDS = {"year", "rating", "duration", "votes"}
LONG_FIELDS = {"budget", "revenue"}  # can be bigger than a Java int

# CSV columns stored as Python literals (lists of strings / dicts)
STRUCTURED_FIELDS = {
    "genres",
    "top_crew",
    "top_cast",
    "all_crew",
    "all_cast",
    "wiki_categories",
}
