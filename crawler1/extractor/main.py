import re
import csv
from pathlib import Path

HTML_FILE = "movies.html"
OUTPUT_FILE = "links.csv"

# Read the HTML file
html = Path(HTML_FILE).read_text(encoding="utf-8")

# Extract URLs from href attributes using regex
links = re.findall(r'href="/movie/(\d+).*?"', html)


# Remove duplicates while preserving order
links = list(dict.fromkeys(links))

# Save links to a text file, one per line
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)

    # Header
    writer.writerow(["movie_id", "is_visited"])

    # One row per movie
    for movie_id in links:
        writer.writerow([movie_id, False])

print(f"Extracted {len(links)} unique movies to {OUTPUT_FILE}")