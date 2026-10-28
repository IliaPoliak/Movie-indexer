import csv
import time
from pathlib import Path
import re

import requests

INPUT_FILE = "links.csv"
OUTPUT_DIR = Path("html_wiki_pages")

BASE_URL = "https://en.wikipedia.org/wiki"

TIMEOUT = (5, 30)
SLEEP = 0.1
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
            movie_title = row["title"].strip()
            movie_year = row["year"].strip()

            # TODO: remove this condition later
            #if i < 1820:
            #    continue

            # Skip movies already marked as visited
            if row["is_visited"].strip().lower() == "true":
                continue

            filename = safe_filename(
                f"{movie_title} ({movie_year})"
            ) + ".html"
            output_file = OUTPUT_DIR / filename


            url1 = f"{BASE_URL}/{movie_title} ({movie_year} film)" # 7050 -> FALSE

            url2 = f"{BASE_URL}/{movie_title} ({movie_year})" # 6955
            url3 = f"{BASE_URL}/{movie_title} (film)" # 4595
            
            url4 = f"{BASE_URL}/{movie_title}" # 792



            try:
                # TODO: change url number here from run to run to match all movies
                response = session.get(url4, timeout=TIMEOUT, headers=HEADERS)
                print(f"\033[1m{i+1}\033[0m / 10000 movies")
                response.raise_for_status()

                # Save the downloaded HTML
                output_file.write_text(
                    response.text,
                    encoding="utf-8"
                )

                # Mark as visited only after saving succeeds
                row["is_visited"] = "True"
                save_csv(rows)

                print(f"Saved: {movie_title} ({movie_year}).html")

            except (requests.RequestException, OSError) as error:
                print(f"Failed: {movie_title} ({movie_year}) — \033[1m{error.response.status_code}\033[0m")

            finally:
                time.sleep(SLEEP)
                print()

    print("Crawling finished.")


def save_csv(rows):
    """Write the updated rows back to the CSV file."""
    with open(INPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=["title", "year", "is_visited"]
        )
        writer.writeheader()
        writer.writerows(rows)


def safe_filename(title: str) -> str:
    # Replace characters forbidden in Windows filenames
    title = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", title)
    title = title.rstrip(". ")
    return title or "untitled"


if __name__ == "__main__":
    main()