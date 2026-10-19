CSV_FILE = "movies.csv"
INDEX_FILE = "inverted_index.json"

# Fields that contribute searchable text.
TEXT_FIELDS = [
    "title",
    "year",
    "genres",
    "description",
    "status",
    "language",
    "top_crew",
    "top_cast",
    "all_crew",
    "all_cast",
]

STRUCTURED_FIELDS = {
    "genres",
    "top_crew",
    "top_cast",
    "all_crew",
    "all_cast",
}
