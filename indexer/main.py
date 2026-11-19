import json
from pathlib import Path
import keyboard
import os
import sys
import time

from pyspark.sql import SparkSession

from config import CSV_FILE, INDEX_FILE
from utils import load_movies, load_movies_spark, build_index, build_index_spark, search


def main(spark):

    if not Path(INDEX_FILE).exists():

        # ----------- #
        # LOAD MOVIES #
        # ----------- #
        start = time.perf_counter()
        
        #movies = load_movies(CSV_FILE) # without spark

        movies_rdd = load_movies_spark(spark, CSV_FILE).cache() # with spark
        movies = [m for _, m in sorted(movies_rdd.collect(), key=lambda x: x[0])]
        
        end = time.perf_counter()
        print(f"Loaded movies in: {end - start:.6f} seconds")

        
        # ----------------------- #
        # BUILD AN INVERTED INDEX #
        # ----------------------- #
        start = time.perf_counter()

        # inverted_index, document_frequencies, document_lengths = build_index(movies) # without spark
        inverted_index, document_frequencies, document_lengths = build_index_spark(movies_rdd) # with spark

        end = time.perf_counter()
        print(f"Built index in: {end - start:.6f} seconds")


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

        # ----------- #
        # LOAD MOVIES #
        # ----------- #
        start = time.perf_counter()
        
        #movies = load_movies(CSV_FILE) # without spark

        movies_rdd = load_movies_spark(spark, CSV_FILE).cache() # with spark
        movies = [m for _, m in sorted(movies_rdd.collect(), key=lambda x: x[0])]
        
        end = time.perf_counter()
        print(f"Loaded movies in: {end - start:.6f} seconds")
        

    while True:
        query = input("\nSearch movies (or type 'exit'): ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        results1 = search(
                    query,
                    movies,
                    inverted_index,
                    document_frequencies,
                    "standard",
                )

        results2 = search(
                        query,
                        movies,
                        inverted_index,
                        document_frequencies,
                        "smoothed",
                    )

        result_selected = 1
        outer_loop_running = True
        mode = "search results" # "search results" | "movie entry"
        while outer_loop_running:
            print("\n"*50)

            if mode == "search results":

                for method in ("standard", "smoothed"):
                    
                    results = results1 if method == "standard" else results2

                    if method == "standard":
                        print()
                        print("┏━┓╺┳╸┏━┓┏┓╻╺┳┓┏━┓┏━┓╺┳┓   ╻╺┳┓┏━╸")
                        print("┗━┓ ┃ ┣━┫┃┗┫ ┃┃┣━┫┣┳┛ ┃┃   ┃ ┃┃┣╸ ")
                        print("┗━┛ ╹ ╹ ╹╹ ╹╺┻┛╹ ╹╹┗╸╺┻┛   ╹╺┻┛╹  ")
                        print()

                    elif method == "smoothed":
                        print()
                        print("┏━┓┏┳┓┏━┓┏━┓╺┳╸╻ ╻┏━╸╺┳┓   ╻╺┳┓┏━╸")
                        print("┗━┓┃┃┃┃ ┃┃ ┃ ┃ ┣━┫┣╸  ┃┃   ┃ ┃┃┣╸ ")
                        print("┗━┛╹ ╹┗━┛┗━┛ ╹ ╹ ╹┗━╸╺┻┛   ╹╺┻┛╹  ")
                        print()

                    if not results:
                        print("No matching movies found.")
                        continue

                    for rank, (movie, score) in enumerate(results[:10], start=1):

                        if (method == "standard" and result_selected == rank) or (method == "smoothed" and result_selected == rank+10):

                            print(
                                "\033[94m"
                                f"> {rank:02d}. "
                                f"\033[1m{movie.get('title', 'Unknown title')}\033[22m "
                                f"({movie.get('year', 'N/A')}) "
                                f"- score: {score:.4f}"
                                "\033[0m"
                            )

                        else:

                            print(
                                f"{rank:02d}. "
                                f"\033[1m{movie.get('title', 'Unknown title')}\033[0m "
                                f"({movie.get('year', 'N/A')}) "
                                f"- score: {score:.4f}"
                            )


                while True:
                    event = keyboard.read_event()

                    # Ignore key-release events
                    if event.event_type != keyboard.KEY_DOWN:
                        continue

                    if event.name == "down":
                        if result_selected != 20:
                            result_selected += 1
                    
                        elif result_selected == 20:
                            result_selected = 1
                    
                        break

                    if event.name == "up":
                        if result_selected != 1:
                            result_selected -= 1
                    
                        elif result_selected == 1:
                            result_selected = 20

                        break

                    elif event.name == "esc":
                        outer_loop_running = False
                        break

                    elif event.name == "enter":
                        mode = "movie entry"
                        break

            elif mode == "movie entry":

                if result_selected <= 10:
                    results = results1
                elif result_selected > 10:
                    results = results2

                for rank, (movie, score) in enumerate(results[:10], start=1):

                    if result_selected == rank or result_selected-10 == rank:

                        print(
                            f"{rank:02d}. "
                            f"\033[1m{movie.get('title', 'Unknown title')}\033[0m "
                            f"({movie.get('year', 'N/A')}) "
                            f"- score: {score:.4f}"
                        )

                        print()
                        genres = movie.get('genres', 'N/A')
                        if genres != 'N/A':
                            print(f"\033[1mGenres:\033[0m ", end="")
                            for i, genre in enumerate(genres):
                                if i != len(genres) - 1:
                                    print(f"{genre}, ", end="")
                                else: 
                                    print(genre)

                        print()
                        print(f"\033[1mDuration:\033[0m {movie.get('duration_in_minutes', 'N/A')} (minutes)")
                        print()
                        print(f"\033[1mRating:\033[0m {movie.get('rating', 'N/A')}% ({movie.get('num_of_ratings', 'N/A')})")
                        print()
                        print(f"\033[1mLanguage:\033[0m {movie.get('language', 'N/A')}")
                        print()
                        print(f"\033[1mBudget:\033[0m {movie.get('budget_usd', 'N/A')}\t\t\033[1mRevenue:\033[0m {movie.get('revenue_usd', 'N/A')}")
                        print()
                        print(f"\033[1mDescription:\033[0m {movie.get('description', 'N/A')}")

                        # TODO: display crew and cast in a table

                while True:
                    event = keyboard.read_event()

                    # Ignore key-release events
                    if event.event_type != keyboard.KEY_DOWN:
                        continue

                    elif event.name == "esc":
                        mode = "search results"
                        break

if __name__ == "__main__":
    
    os.environ["PYSPARK_PYTHON"] = sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

    
    spark = (SparkSession.builder.appName("MovieIndex").master("local[*]")
         .config("spark.driver.memory", "4g")
         .config("spark.ui.enabled", "false")
         .getOrCreate())
    main(spark)
    spark.stop()
