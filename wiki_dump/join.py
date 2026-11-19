from collections import defaultdict
from regex_extraction import YEAR_RE, norm_title


def to_year(y):
    m = YEAR_RE.search(str(y or ""))
    return int(m.group(1)) if m else None


def build_wiki_index(wiki_recs):
    """normalized title -> list of wiki records"""
    idx = defaultdict(list)
    for w in wiki_recs:
        idx[w["key"]].append(w)
    return idx


def best_match(movie, wiki_index):
    """Same normalized title, year within +-1, closest year wins."""
    my = to_year(movie.get("year"))
    if my is None:
        return None
    candidates = [
        w for w in wiki_index.get(norm_title(movie.get("title")), [])
        if w["year"] is not None and abs(my - w["year"]) <= 1
    ]
    return min(candidates, key=lambda w: abs(my - w["year"])) if candidates else None


def join_with_wiki(movies, wiki_recs):
    """movies: list of (doc_id, movie_dict); wiki_recs: list of wiki dicts.
    Returns list of (doc_id, movie, wiki_or_None)."""
    wiki_index = build_wiki_index(wiki_recs)
    return [(doc_id, m, best_match(m, wiki_index)) for doc_id, m in movies]