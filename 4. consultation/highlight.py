# Highlighting the search terms in the indexed text of a movie
from java.util import HashSet
from org.apache.lucene.analysis.tokenattributes import CharTermAttribute, OffsetAttribute
from org.apache.lucene.index import Term
from org.apache.lucene.search import MultiTermQuery, QueryVisitor

from config import INT_FIELDS, LONG_FIELDS
from lucene_index import text_fields, number_fields
from lucene_search import make_parser, parse_query, RANGE_RE


def make_highlight_parser():
    """Same parser as for searching, but fuzzy/wildcard queries get rewritten into
    plain term queries, so we can see which real words they matched."""
    parser = make_parser()
    parser.setMultiTermRewriteMethod(MultiTermQuery.SCORING_BOOLEAN_REWRITE)
    return parser


def query_terms(query_text, searcher, parser):
    """{field: set of terms} the query looks for, as the analyzer stored them in the index
    (e.g. plot:heists -> {"plot": {"heist"}}). Terms after NOT are left out."""
    terms = {}
    try:
        query = searcher.rewrite(parse_query(query_text, parser))
        found = HashSet()
        query.visit(QueryVisitor.termCollector(found))
        for t in found.toArray():
            t = Term.cast_(t)
            terms.setdefault(t.field(), set()).add(t.text())
    except Exception:
        pass   # e.g. a wildcard that matches too many words: show the page without highlights

    for m in RANGE_RE.finditer(query_text):          # numeric fields used in a range
        if m.group(1) in INT_FIELDS | LONG_FIELDS:
            terms.setdefault(m.group(1), set()).add("*")
    return terms


def term_spans(analyzer, field, text, field_terms):
    """[(start, end)] of every word in the text that is a query term.
    The text goes through the field's analyzer (same as when indexing),
    which also tells where each token is in the original text (offsets)."""
    if not field_terms or not text:
        return []

    stream = analyzer.tokenStream(field, text)
    term_attr = CharTermAttribute.cast_(stream.addAttribute(CharTermAttribute.class_))
    offset_attr = OffsetAttribute.cast_(stream.addAttribute(OffsetAttribute.class_))
    stream.reset()

    spans = []
    while stream.incrementToken():
        if term_attr.toString() in field_terms:
            spans.append((offset_attr.startOffset(), offset_attr.endOffset()))

    stream.end()
    stream.close()
    return spans


def indexed_fields(movie, terms, analyzer):
    """{field: (value, highlight)} for everything the Lucene index has about the movie.
    Text fields: highlight = [(start, end)] spans, numbers: highlight = True/False."""
    fields = {}
    for field, text in text_fields(movie).items():
        fields[field] = (text or "", term_spans(analyzer, field, text, terms.get(field)))
    for field, value in number_fields(movie).items():
        fields[field] = (value, field in terms)
    wiki = "yes" if movie.get("wiki_matched") == "1" else "no"
    fields["wiki"] = (wiki, wiki in terms.get("wiki", ()))
    return fields
