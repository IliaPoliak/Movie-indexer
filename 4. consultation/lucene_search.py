# Searching the PyLucene index
import re

from java.lang import Float
from java.nio.file import Paths
from java.util import HashMap
from org.apache.lucene.document import IntField, LongField
from org.apache.lucene.index import DirectoryReader
from org.apache.lucene.queryparser.classic import MultiFieldQueryParser
from org.apache.lucene.search import BooleanClause, BooleanQuery, IndexSearcher, MatchAllDocsQuery
from org.apache.lucene.store import FSDirectory

from config import INDEX_DIR, TEXT_FIELDS, INT_FIELDS, LONG_FIELDS, RESULTS
from lucene_index import make_analyzer
from utils import directors

# year:[1990 TO 1999]   rating:>=80   duration:<90   year:1994
RANGE_RE = re.compile(r"\b(\w+):(?:\[(\d+) TO (\d+)\]|(>=|<=|>|<)?(\d+))")


def open_searcher():
    reader = DirectoryReader.open(FSDirectory.open(Paths.get(INDEX_DIR)))
    return IndexSearcher(reader)


def make_parser():
    """Query without a field name searches all TEXT_FIELDS, each with its boost.
    The classic QueryParser syntax gives us AND/OR/NOT, "phrases", fuzzy~, wildcard*, field:term."""
    boosts = HashMap()
    for field, boost in TEXT_FIELDS.items():
        boosts.put(field, Float(boost))
    return MultiFieldQueryParser(list(TEXT_FIELDS), make_analyzer(), boosts)


def range_query(field, low, high):
    if field in LONG_FIELDS:
        return LongField.newRangeQuery(field, low, high)
    return IntField.newRangeQuery(field, low, high)


def parse_query(text, parser):
    """Numeric conditions become range filters, the rest goes to the QueryParser.
    (The classic QueryParser would treat numbers as text, so ranges are handled here.)"""
    filters = []

    def to_filter(m):
        field, low, high, op, value = m.groups()
        if field not in INT_FIELDS | LONG_FIELDS:
            return m.group(0)                    # e.g. title:1917, leave it to the QueryParser
        if low is None:
            n, top = int(value), (2**63 - 1 if field in LONG_FIELDS else 2**31 - 1)
            low, high = {None: (n, n), ">": (n + 1, top), ">=": (n, top),
                         "<": (0, n - 1), "<=": (0, n)}[op]
        filters.append(range_query(field, int(low), int(high)))
        return " "

    text = RANGE_RE.sub(to_filter, text)
    # drop AND/OR left hanging where a range was cut out: "horror AND year:1999" -> "horror"
    text = re.sub(r"\b(?:AND|OR)\s+(?=(?:AND|OR)\b)", "", text)
    text = re.sub(r"^\s*(?:AND|OR)\b|\b(?:AND|OR|NOT)\s*$", "", text.strip()).strip()

    # MultiFieldQueryParser also has static parse(...) methods, so in PyLucene
    # the normal parser.parse(text) is called like this:
    query = MultiFieldQueryParser.parse(parser, text) if text else MatchAllDocsQuery()
    if not filters:
        return query

    builder = BooleanQuery.Builder()
    builder.add(query, BooleanClause.Occur.MUST)
    for f in filters:
        builder.add(f, BooleanClause.Occur.FILTER)  # must match, but does not change the score
    return builder.build()


def search(query_text, searcher, parser, movies, n=RESULTS):
    """Returns ([(movie, score), ...], number of all matching documents)."""
    query = parse_query(query_text, parser)
    top = searcher.search(query, n)
    stored = searcher.storedFields()
    results = [(movies[int(stored.document(hit.doc).get("doc_id"))], hit.score)
               for hit in top.scoreDocs]
    return results, searcher.count(query)


GENERIC_CATEGORY_RE = re.compile(r"^\d|IMAX|4DX|Dolby|ScreenX|D-Box|-language films$")


def similar_query(movie, max_cast=5, max_categories=15):
    """A normal query string built from the movie itself: films that share its genres,
    director, main actors or wiki categories score high. The movie itself is excluded.
    e.g. genres:"Action"^3 director:"Sam Raimi"^2 cast:"Tobey Maguire" ... -doc_id:123"""
    def quote(text):
        return '"' + text.replace("\\", " ").replace('"', " ") + '"'

    parts = [f"genres:{quote(g)}^3" for g in movie.get("genres") or []]
    parts += [f"director:{quote(d)}^2" for d in directors(movie)]
    parts += [f"cast:{quote(p['name'])}" for p in (movie.get("top_cast") or [])[:max_cast]]
    # skip categories that say nothing about the film itself ("2002 films", "American IMAX films")
    categories = [c for c in movie.get("wiki_categories") or [] if not GENERIC_CATEGORY_RE.search(c)]
    parts += [f"categories:{quote(c)}" for c in categories[:max_categories]]

    if not parts:
        return None
    return " ".join(parts) + f" -doc_id:{movie['doc_id']}"
