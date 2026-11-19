import ast
import csv
import html
import re

from config import STRUCTURED_FIELDS

csv.field_size_limit(2**31 - 1)  # crew lists and plots are longer than the default limit


# ---------- loading ----------
def load_movies(filename):
    """Load movies_enriched.csv (movies + wiki columns from the Spark join)."""
    print(f"Loading movies from {filename} ...")
    movies = []

    with open(filename, "r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            for field in STRUCTURED_FIELDS:
                row[field] = parse_structured(row.get(field, ""))
            for field, value in row.items():
                if field.startswith("wiki_") and isinstance(value, str):
                    row[field] = clean_wiki_value(value)
            row["doc_id"] = len(movies)              # same number as in both indexes
            movies.append(row)

    print(f"Loaded {len(movies)} movies")
    return movies


def parse_structured(value):
    """Lists/dicts are stored in the CSV as Python literals."""
    if not value:
        return []
    try:
        return ast.literal_eval(value)
    except (ValueError, SyntaxError):
        return []


def clean_wiki_value(text):
    """Fix two leftovers of the wiki extraction: '&nbsp;' and the infobox's closing '}}'."""
    text = html.unescape(text).replace("\xa0", " ")
    return re.sub(r"\s*\}\}\s*$", "", text).strip()


# ---------- small helpers ----------
def to_int(value):
    """'225,000,000' -> 225000000, '' -> None"""
    digits = re.sub(r"\D", "", str(value or ""))
    return int(digits) if digits else None


def join(parts):
    """Join non-empty strings into one text ('&#39;' from the scraped CSV -> "'")."""
    return ", ".join(html.unescape(p) for p in parts if p)


def people(movie, kind):
    """All crew or cast entries of a movie (falls back to the top_ list)."""
    return movie.get(f"all_{kind}") or movie.get(f"top_{kind}") or []


def directors(movie):
    """Director names from the CSV. all_crew often misses the director, top_crew has it."""
    crew = (movie.get("top_crew") or []) + (movie.get("all_crew") or [])
    return list(dict.fromkeys(p["name"] for p in crew if p.get("role") == "Director"))
