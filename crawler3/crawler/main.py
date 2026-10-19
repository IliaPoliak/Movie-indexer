import csv
import time
from pathlib import Path

import requests

INPUT_FILE = "links.csv"
OUTPUT_DIR = Path("html_pages_crew")

BASE_URL = "https://www.themoviedb.org/movie"
LANG = "language=en-US"

TIMEOUT = (5, 30)
SLEEP = 3
HEADERS = {
    "User-Agent": (
        "UniversityProjectMovieCrawler/1.0 "
        "(educational research project; contact: xpoliaki@stuba.sk)"
    ),
    "Accept": "text/html,application/xhtml+xml",
}

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    with open(INPUT_FILE, newline="", encoding="utf-8") as csvfile:
        rows = list(csv.DictReader(csvfile))

    with requests.Session() as session:
        session.headers.update(HEADERS)

        for i, row in enumerate(rows):
            movie_id = row["movie_id"].strip()

            # Skip movies already marked as visited
            if row["is_visited"].strip().lower() == "true":
                continue

            output_file = OUTPUT_DIR / f"{movie_id}_crew.html"
            url = f"{BASE_URL}/{movie_id}/cast?{LANG}"

            try:
                response = session.get(url, timeout=TIMEOUT, headers=HEADERS)
                response.raise_for_status()

                # Save the downloaded HTML
                output_file.write_text(
                    response.text,
                    encoding="utf-8"
                )

                # Mark as visited only after saving succeeds
                row["is_visited"] = "True"
                save_csv(rows)

                print(f"Saved: {movie_id}.html")
                print(f"Saved: \033[1m{i}\033[0m / 10000 movies")

            except (requests.RequestException, OSError) as error:
                print(f"Failed: {movie_id} — {error}")

            finally:
                time.sleep(SLEEP)

    print("Crawling finished.")


def save_csv(rows):
    """Write the updated rows back to the CSV file."""
    with open(INPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=["movie_id", "is_visited"]
        )
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()