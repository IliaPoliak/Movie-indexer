# Building the PyLucene index
from java.nio.file import Paths
from java.util import HashMap
from org.apache.lucene.analysis.en import EnglishAnalyzer
from org.apache.lucene.analysis.miscellaneous import PerFieldAnalyzerWrapper
from org.apache.lucene.analysis.standard import StandardAnalyzer
from org.apache.lucene.document import Document, Field, IntField, LongField, StringField, TextField
from org.apache.lucene.index import IndexWriter, IndexWriterConfig
from org.apache.lucene.store import FSDirectory

from config import INDEX_DIR, ENGLISH_FIELDS, LONG_FIELDS
from utils import to_int, join, people, directors


def make_analyzer():
    """EnglishAnalyzer for long English text, StandardAnalyzer for everything else.
    The same analyzer must be used when indexing and when parsing queries."""
    per_field = HashMap()
    for field in ENGLISH_FIELDS:
        per_field.put(field, EnglishAnalyzer())
    return PerFieldAnalyzerWrapper(StandardAnalyzer(), per_field)


def text_fields(movie):
    """Searchable text of one movie: CSV data + wiki data (from the join)."""
    crew, cast = people(movie, "crew"), people(movie, "cast")
    return {
        "title": movie.get("title"),
        "director": join(directors(movie) + [movie.get("wiki_director")]),
        "cast": join([p["name"] for p in cast] + [movie.get("wiki_starring")]),
        "character": join(p.get("role") for p in cast),
        "genres": join(movie.get("genres") or []),
        "description": movie.get("description"),
        "plot": movie.get("wiki_plot"),
        "categories": join(movie.get("wiki_categories") or []),
        "crew": join([p["name"] for p in crew]
                     + [movie.get(f"wiki_{k}") for k in ("music", "cinematography", "writer", "producer")]),
        "company": join([movie.get("wiki_production_company"), movie.get("wiki_distributor")]),
        "based_on": movie.get("wiki_based_on"),
        "country": movie.get("wiki_country"),
        "language": join([movie.get("language"), movie.get("wiki_language")]),
    }


def number_fields(movie):
    """Numeric values of one movie, used for range queries."""
    return {
        "year": to_int(movie.get("year")) or to_int(movie.get("wiki_year")),
        "rating": to_int(movie.get("rating")),
        "duration": to_int(movie.get("duration_in_minutes")),
        "votes": to_int(movie.get("num_of_ratings")),
        "budget": to_int(movie.get("budget_usd")),
        "revenue": to_int(movie.get("revenue_usd")),
    }


def make_document(doc_id, movie):
    doc = Document()

    # doc_id is the only stored field: it points back to the movie in the CSV,
    # which already has everything we need for showing a result
    doc.add(StringField("doc_id", str(doc_id), Field.Store.YES))

    # not analyzed, exact value: lets you filter with wiki:yes / wiki:no
    doc.add(StringField("wiki", "yes" if movie.get("wiki_matched") == "1" else "no", Field.Store.NO))

    for name, text in text_fields(movie).items():
        if text:
            doc.add(TextField(name, text, Field.Store.NO))

    for name, value in number_fields(movie).items():
        if value is None:
            continue
        if name in LONG_FIELDS:
            doc.add(LongField(name, value, Field.Store.NO))
        else:
            doc.add(IntField(name, value, Field.Store.NO))

    return doc


def build_index(movies):
    print("Building Lucene index...")
    config = IndexWriterConfig(make_analyzer())
    config.setOpenMode(IndexWriterConfig.OpenMode.CREATE)  # always start from an empty index
    writer = IndexWriter(FSDirectory.open(Paths.get(INDEX_DIR)), config)

    for doc_id, movie in enumerate(movies):
        writer.addDocument(make_document(doc_id, movie))
        if (doc_id + 1) % 1000 == 0:
            print(f"Indexed movie: {doc_id + 1} / {len(movies)}")

    writer.commit()
    writer.close()
    print(f"Saved index to {INDEX_DIR}")
