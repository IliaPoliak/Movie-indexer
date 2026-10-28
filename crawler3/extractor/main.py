import csv
import re
from pathlib import Path

INPUT_FILE = "movies_in.csv"
OUTPUT_FILE = "movies_out.csv"
HTML_DIR = Path("html_pages_crew")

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
    "all_crew",
    "all_cast"
]

def main():
    with open(INPUT_FILE, newline="", encoding="utf-8") as csvfile:
        rows = list(csv.DictReader(csvfile))

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for index, row in enumerate(rows, start=1):
            movie_id = row["id"]
            title = row["title"]
            year = row["year"]
            genres = row["genres"]
            duration_in_minutes = row["duration_in_minutes"]
            rating = row["rating"]
            num_of_ratings = row["num_of_ratings"]
            description = row["description"]
            status = row["status"]
            language = row["language"]
            budget_usd = row["budget_usd"]
            revenue_usd = row["revenue_usd"]
            top_crew = row["top_crew"]
            top_cast = row["top_cast"]
            
            movie = extract_movie(
                movie_id, 
                title, 
                year, 
                genres, 
                duration_in_minutes, 
                rating,
                num_of_ratings,
                description,
                status,
                language,
                budget_usd,
                revenue_usd,
                top_crew,
                top_cast
            )

            writer.writerow(movie)
            print(f"Processed {index}/{len(rows)}: {movie_id}")


def extract_text(pattern, html, index=1, default=""):
    """Return the first captured group, or a default value."""
    match = re.search(pattern, html, re.DOTALL | re.IGNORECASE)
    return match.group(index).strip() if match else default


def extract_movie(
        movie_id, 
        title, 
        year, 
        genres, 
        duration_in_minutes, 
        rating,
        num_of_ratings,
        description,
        status,
        language,
        budget_usd,
        revenue_usd,
        top_crew,
        top_cast
    ):

    html_file = HTML_DIR / f"{movie_id}_crew.html"

    html = html_file.read_text(encoding="utf-8")

    movie = {
        "id": movie_id,
        "title": title,
        "year": year,
        "genres": genres,
        "duration_in_minutes": duration_in_minutes,
        "rating": rating,
        "num_of_ratings": num_of_ratings,
        "description": description,
        "status": status,
        "language": language,
        "budget_usd": budget_usd,
        "revenue_usd": revenue_usd,
        "top_crew": top_crew,
        "top_cast": top_cast,
        "all_crew": "",
        "all_cast": ""
    }


    # 14. ALL CREW
    crew_tags = extract_text(
        r'<section class="panel pad">\s*'
        r'<h3>Crew <span>\d+</span></h3>\s*'
        r'(.*?)'
        r'</section>',
        html,
    )
        
    crew_tags = re.split(r'</li>\s*<li>', crew_tags)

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
            r'<p class="episode_count_crew">'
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
        movie["all_crew"] = ""
    else:
        movie["all_crew"] = crew


    # 15. ALL CAST
    cast_tags = extract_text(
        r'<section class="panel pad">\s*'
        r'<h3>Cast <span>\d+</span></h3>\s*'
        r'(.*?)'
        r'</section>',
        html,
    )

    cast_tags = re.split(r'</li>\s*<li', cast_tags)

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
        movie["all_cast"] = ""
    else:
        movie["all_cast"] = cast
            
    return movie
    

if __name__ == "__main__":
    main()