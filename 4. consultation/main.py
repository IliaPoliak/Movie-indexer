import time
from pathlib import Path

import lucene

from config import DATA_FILE, OLD_INDEX_FILE, INDEX_DIR, RESULTS
from utils import load_movies
from old_index import load_old_index, search as old_search
from lucene_index import build_index, make_analyzer
from lucene_search import open_searcher, make_parser, similar_query, search as lucene_search
from highlight import make_highlight_parser, query_terms
from ui import HEADERS, browse, read_query, print_syntax_help


def main():
    # ----------- #
    # LOAD MOVIES #
    # ----------- #
    start = time.perf_counter()
    movies = load_movies(DATA_FILE)
    print(f"Loaded movies in: {time.perf_counter() - start:.2f} seconds")

    # ------------------------- #
    # BUILD / OPEN LUCENE INDEX #
    # ------------------------- #
    if not Path(INDEX_DIR).exists():
        start = time.perf_counter()
        build_index(movies)
        print(f"Built Lucene index in: {time.perf_counter() - start:.2f} seconds")
    else:
        print(f"Using existing Lucene index in {INDEX_DIR} (delete the folder to rebuild)")

    searcher = open_searcher()
    parser = make_parser()
    highlight_parser = make_highlight_parser()
    analyzer = make_analyzer()

    def similar(movie):
        """Similar films, for the S key on a movie page."""
        query = similar_query(movie)
        if query is None:
            return "", [], 0, {}
        results, count = lucene_search(query, searcher, parser, movies)
        return query, results, count, query_terms(query, searcher, highlight_parser)

    # old index, only for comparison
    old_inverted_index, old_document_frequencies = load_old_index(OLD_INDEX_FILE)
    print(f"Loaded old index from {OLD_INDEX_FILE}")

    # ------ #
    # SEARCH #
    # ------ #
    print()
    print_syntax_help()
    while True:
        print()
        query = read_query("Search movies (or type 'exit'): ").strip()
        if query.lower() == "exit":
            break
        if not query:
            continue

        start = time.perf_counter()
        old_all = old_search(query, movies, old_inverted_index, old_document_frequencies)
        old_time = (time.perf_counter() - start) * 1000

        start = time.perf_counter()
        error = None
        try:
            new_results, new_count = lucene_search(query, searcher, parser, movies)
        except Exception as e:                       # e.g. unbalanced quotes or brackets
            error = e.getJavaException().toString() if hasattr(e, "getJavaException") else repr(e)
            new_results, new_count = [], 0
        new_time = (time.perf_counter() - start) * 1000

        old_info = f"TF-IDF, {len(old_all)} matches, {old_time:.1f} ms"
        new_info = f"Lucene BM25, {new_count} matches, {new_time:.1f} ms"
        if error:                                    # shown in the header, the screen gets cleared
            new_info = f"\033[91mLucene error: {error}\033[0m"

        terms = query_terms(query, searcher, highlight_parser)   # words to highlight on the movie page
        lists = [(HEADERS["old"], old_info, old_all[:RESULTS]),
                 (HEADERS["new"], new_info, new_results)]
        browse(query, lists, terms, analyzer, similar)


if __name__ == "__main__":
    lucene.initVM(vmargs=["-Djava.awt.headless=true"])
    main()
