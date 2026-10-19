import json
from pathlib import Path

from config import CSV_FILE, INDEX_FILE
from utils import load_movies, build_index, search


def main():

    if not Path(INDEX_FILE).exists():

        movies = load_movies(CSV_FILE)

        inverted_index, document_frequencies, document_lengths = (
            build_index(movies)
        )

        # Save the index and supporting information.
        saved_index = {
            "total_documents": len(movies),
            "inverted_index": inverted_index,
            "document_frequencies": document_frequencies,
            "document_lengths": document_lengths,
        }

        Path(INDEX_FILE).write_text(
            json.dumps(saved_index, ensure_ascii=False),
            encoding="utf-8",
        )

        print(f"Indexed {len(movies)} movies.")
        print(f"Indexed {len(inverted_index)} unique terms.")
        print(f"Saved index to {INDEX_FILE}")

    else:
        saved_index = json.loads(
            Path(INDEX_FILE).read_text(encoding="utf-8")
        )

        inverted_index = saved_index["inverted_index"]
        document_frequencies = saved_index["document_frequencies"]
        document_lengths = saved_index["document_lengths"]

        print(f"Loaded data from {INDEX_FILE}")
        print()

        movies = load_movies(CSV_FILE)
        

    while True:
        query = input("\nSearch movies (or type 'exit'): ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        for method in ("standard", "smoothed"):
            results = search(
                query,
                movies,
                inverted_index,
                document_frequencies,
                method,
            )

            if method == "standard":
                print("")
                print("┏━┓╺┳╸┏━┓┏┓╻╺┳┓┏━┓┏━┓╺┳┓   ╻╺┳┓┏━╸")
                print("┗━┓ ┃ ┣━┫┃┗┫ ┃┃┣━┫┣┳┛ ┃┃   ┃ ┃┃┣╸ ")
                print("┗━┛ ╹ ╹ ╹╹ ╹╺┻┛╹ ╹╹┗╸╺┻┛   ╹╺┻┛╹  ")
                print()

            elif method == "smoothed":
                print("┏━┓┏┳┓┏━┓┏━┓╺┳╸╻ ╻┏━╸╺┳┓   ╻╺┳┓┏━╸")
                print("┗━┓┃┃┃┃ ┃┃ ┃ ┃ ┣━┫┣╸  ┃┃   ┃ ┃┃┣╸ ")
                print("┗━┛╹ ╹┗━┛┗━┛ ╹ ╹ ╹┗━╸╺┻┛   ╹╺┻┛╹  ")
                print()

            if not results:
                print("No matching movies found.")
                continue

            for rank, (movie, score) in enumerate(results[:10], start=1):
                print(
                    f"{rank:02d}. "
                    f"\033[1m{movie.get('title', 'Unknown title')}\033[0m "
                    f"({movie.get('year', 'N/A')}) "
                    f"- score: {score:.4f}"
                )

                genres = movie.get('genres', 'N/A')
                if genres != 'N/A':
                    print(f"    Genres: ", end="")
                    for i, genre in enumerate(genres):
                        if i != len(genres) - 1:
                            print(f"{genre}, ", end="")
                        else: 
                            print(genre)
                                            
                print()


if __name__ == "__main__":
    main()
