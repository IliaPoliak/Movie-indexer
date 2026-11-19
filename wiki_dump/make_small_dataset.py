import bz2, csv, random, re, os, time
from regex_extraction import parse_wiki_page, norm_title, YEAR_RE

SRC_WIKI   = "./data/wikipedia/enwiki-pages-articles.xml.bz2"
SRC_CSV    = "./movies.csv"
SCAN_BYTES = 1_000 * 1024 * 1024           # scan only the first ~1 GB of the dump
N_MATCHING = 300
N_OTHER    = 200
N_WIKI_EXTRA = 300

T0 = time.perf_counter()
def log(msg):
    print(f"[{time.perf_counter() - T0:7.1f}s] {msg}", flush=True)

os.makedirs("small", exist_ok=True)
random.seed(42)

stats = {"pages": 0, "film_candidates": 0, "parsed": 0}

def iter_pages(path, limit):
    buf, read, next_report = "", 0, 0
    with bz2.open(path, "rt", encoding="utf-8", errors="replace") as f:
        while read < limit:
            chunk = f.read(8 * 1024 * 1024)
            if not chunk:
                log("reached end of dump")
                break
            read += len(chunk)
            buf += chunk
            *pages, buf = buf.split("</page>")
            for p in pages:
                yield p + "</page>"

            # progress every ~50 MB
            if read >= next_report:
                log(f"scanned {read / 1024**2:,.0f} / {limit / 1024**2:,.0f} MB | "
                    f"pages: {stats['pages']:,} | film candidates: {stats['film_candidates']:,} | "
                    f"parsed films: {stats['parsed']:,}")
                next_report += 50 * 1024 * 1024

# 1. find film pages in the slice
log(f"Step 1: scanning {SRC_WIKI}")
film_pages = {}                            # norm title -> raw page
for page in iter_pages(SRC_WIKI, SCAN_BYTES):
    stats["pages"] += 1
    if "nfobox film" not in page:
        continue
    stats["film_candidates"] += 1
    rec = parse_wiki_page(page)
    if rec and rec["key"]:
        stats["parsed"] += 1
        film_pages.setdefault(rec["key"], page)
log(f"Step 1 done: {stats['pages']:,} pages, {stats['film_candidates']:,} with infobox, "
    f"{stats['parsed']:,} parsed, {len(film_pages):,} unique titles")

# 2. pick CSV movies
log(f"Step 2: reading {SRC_CSV}")
with open(SRC_CSV, encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    rows = list(reader)
log(f"Loaded {len(rows):,} CSV rows, columns: {fields}")

matching = [r for r in rows if norm_title(r["title"]) in film_pages]
others   = [r for r in rows if norm_title(r["title"]) not in film_pages]
log(f"CSV movies with a wiki candidate: {len(matching):,} | without: {len(others):,}")

if len(matching) < N_MATCHING:
    log(f"WARNING: only {len(matching)} matching movies (wanted {N_MATCHING}). "
        f"Increase SCAN_BYTES.")

sample_m = random.sample(matching, min(N_MATCHING, len(matching)))
sample_o = random.sample(others, min(N_OTHER, len(others)))
sample = sample_m + sample_o
random.shuffle(sample)
log(f"Sampled {len(sample_m)} matching + {len(sample_o)} non-matching movies")

# 3. write the small CSV
with open("small/movies.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(sample)
log(f"Step 3: wrote small/movies.csv ({len(sample)} rows)")

# 4. write the small wiki file
keys = {norm_title(r["title"]) for r in sample_m}
extra = random.sample([k for k in film_pages if k not in keys],
                      min(N_WIKI_EXTRA, len(film_pages) - len(keys)))
with open("small/wiki.xml", "w", encoding="utf-8") as f:
    f.write("<mediawiki>\n")
    for k in list(keys) + extra:
        f.write(film_pages[k] + "\n")
    f.write("</mediawiki>\n")
log(f"Step 4: wrote small/wiki.xml ({len(keys)} matching + {len(extra)} extra pages)")
log("Done.")