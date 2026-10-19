import csv
import re
from pathlib import Path

INPUT_FILE = "links.csv"
OUTPUT_FILE = "movies.csv"
HTML_DIR = Path("html_pages")

fieldnames = [
    "id",
    "title",
    "year",
    "genres",
    "duration_in_minutes",
    "rating",
    "num_of_ratings",
    "description",
    "status",
    "language",
    "budget_usd",
    "revenue_usd",
    "top_crew",
    "top_cast",
]

def main():
    with open(INPUT_FILE, newline="", encoding="utf-8") as csvfile:
        rows = list(csv.DictReader(csvfile))

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for index, row in enumerate(rows, start=1):
            movie_id = row["movie_id"].strip()

            movie = extract_movie(movie_id)

            writer.writerow(movie)
            print(f"Processed {index}/{len(rows)}: {movie_id}")


def extract_text(pattern, html, index=1, default=""):
    """Return the first captured group, or a default value."""
    match = re.search(pattern, html, re.DOTALL | re.IGNORECASE)
    return match.group(index).strip() if match else default


def extract_movie(movie_id):
    html_file = HTML_DIR / f"{movie_id}.html"

    html = html_file.read_text(encoding="utf-8")

    movie = {
        "id": movie_id,
        "title": "",
        "year": "",
        "genres": "",
        "duration_in_minutes": "",
        "rating": "",
        "num_of_ratings": "",
        "description": "",
        "status": "",
        "language": "",
        "budget_usd": "",
        "revenue_usd": "",
        "top_crew": "",
        "top_cast": "",
    }


    # 1. TITLE
    movie["title"] = extract_text(
        r'<div class="title ott_(true|false)" dir="auto">\s*'
        r'<h2 class="\d+">\s*'
        r'<a href="/movie/[^"]+">\s*(.*?)\s*</a>',        
        html,
        index=2
    )
    movie["title"] = movie["title"].replace("&#39;", "'")
    movie["title"] = movie["title"].replace("&amp;", "&")
    movie["title"] = movie["title"].replace("&quot;", "\"")


    # 2. YEAR
    movie["year"] = extract_text(
        r'<div class="title ott_(true|false)" dir="auto">\s*'
        r'<h2 class="\d+">\s*'
        r'<a href="/movie/[^"]+">\s*.*?\s*</a>\s*'
        r'<span class="tag release_date">\((\d{4})\)</span>',        
        html,
        index=2
    )


    # 3. GENRES
    genre_tags = extract_text(
        r'<span class="genres">\s*'
        r'(.*?)'
        r'</span>',
        html,
    )
    
    genre_tags = re.split(r",\sand\s|,\s|\sand\s", genre_tags)

    genres = []

    for genre_tag in genre_tags:
        genres.append(extract_text(r'<a.*?">(.*?)</a>', genre_tag))

    if genres[0] == "":
        movie["genres"] = ""
    else:
        movie["genres"] = genres


    # 4. DURATION
    duration = extract_text(
        r'<span class="runtime">\s*'
        r'(\d*h?\s*\d*m?)\s*'
        r'</span>',
        html,
    )
    
    hours = re.search(r"(\d+)h", duration)
    minutes = re.search(r"(\d+)m", duration)
    
    movie["duration_in_minutes"] = ( int(hours.group(1)) * 60 if hours else 0 ) + ( int(minutes.group(1)) if minutes else 0 )
    if movie["duration_in_minutes"] == 0:
        movie["duration_in_minutes"] = ""


    # 5. RAITING
    movie["rating"] = extract_text(
        r'<div class="user_score_chart" data-percent="(\d*)"',
        html,
    )


    # 6. NUM OF RAITINGS
    movie["num_of_ratings"] = extract_text(
        r'"ratingCount":(\d*),',
        html,
    )

    if movie["num_of_ratings"] == "" and movie["rating"] == "0":
        movie["rating"] = ""
    

    # 7. DESCRIPTION
    movie["description"] = extract_text(
        r'<div class="overview" dir="auto">\s*'
        r'<p>(.*?)</p>\s*'
        r'</div>',
        html,
    )
    if "We don't have an overview translated in English. Help us expand our database by adding one." in movie["description"]:
        movie["description"] = ""


    # 8. STATUS
    movie["status"] = extract_text(
        r'<p>\s*'
        r'<strong><bdi>Status</bdi></strong> (.*?)\s*'
        r'</p>',
        html,
    )


    # 9. LANGUAGE
    movie["language"] = extract_text(
        r'<p>\s*'
        r'<strong><bdi>Original Language</bdi></strong> (.*?)\s*'
        r'</p>',
        html,
    )


    # 10. BUDGET USD
    movie["budget_usd"] = extract_text(
        r'<p>\s*'
        r'<strong><bdi>Budget</bdi></strong> \$(.*?)\s*'
        r'</p>',
        html,
    )


    # 11. REVENUE USD
    movie["revenue_usd"] = extract_text(
        r'<p>\s*'
        r'<strong><bdi>Revenue</bdi></strong> \$(.*?)\s*'
        r'</p>',
        html,
    )


    # 12. TOP CREW
    crew_tags = extract_text(
        r'<ol class="people no_image">\s*'
        r'(.*?)'
        r'</ol>',
        html,
    )
        
    crew_tags = re.split(r'</li>\s*<li class="profile">', crew_tags)

    crew = []
    
    for crew_tag in crew_tags:
        name = extract_text(
            r'<p>\s*'
            r'<a href=".*?">\s*'
            r'(.*?)'
            r'</a>\s*'
            r'</p>', 
            crew_tag
        )

        id = extract_text(
            r'<p>\s*'
            r'<a href="/person/(\d*).*?">\s*'
            r'.*?'
            r'</a>\s*'
            r'</p>', 
            crew_tag
        )
 
        role = extract_text(
            r'<p class="character">'
            r'(.*?)'
            r'</p>', 
            crew_tag
        )
        
        crew.append({
            "name": name,
            "id": id,
            "role": role
        })

    if crew[0]["name"] == "" and crew[0]["id"] == "" and crew[0]["role"] == "":
        movie["top_crew"] = ""
    else:
        movie["top_crew"] = crew


    # 13. TOP CAST
    cast_tags = extract_text(
        r'<ol class="people scroller">\s*'
        r'(.*?)'
        r'</ol>',
        html,
    )

    cast_tags = re.split(r'</li>\s*<li class="card">', cast_tags)

    cast = []
  
    for cast_tag in cast_tags:
        name = extract_text(
            r'<p>\s*'
            r'<a href=".*?">\s*'
            r'(.*?)'
            r'</a>\s*'
            r'</p>', 
            cast_tag
        )

        id = extract_text(
            r'<p>\s*'
            r'<a href="/person/(\d*).*?">\s*'
            r'.*?'
            r'</a>\s*'
            r'</p>', 
            cast_tag
        )
 
        role = extract_text(
            r'<p class="character">'
            r'(.*?)'
            r'</p>', 
            cast_tag
        )
        
        cast.append({
            "name": name,
            "id": id,
            "role": role
        })

    if cast[0]["name"] == "" and cast[0]["id"] == "" and cast[0]["role"] == "":
        movie["top_cast"] = ""
    else:
        movie["top_cast"] = cast
        
    return movie
    


if __name__ == "__main__":
    main()