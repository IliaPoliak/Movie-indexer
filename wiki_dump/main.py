import os, sys, time, json, csv, glob
from pyspark.sql import SparkSession

from utils import load_movies_spark
from read_dump import load_wiki_pages
from regex_extraction import parse_wiki_page
from join import join_with_wiki

CSV_FILE = "./movies.csv"
WIKI_FILE = "./data/wikipedia/enwiki-pages-articles.xml.bz2"
OUTPUT_JSONL = "./joined.jsonl"
OUTPUT_CSV = "./movies_enriched.csv"

OUT_DIR = os.path.abspath("output/wiki_parts")   # absolute: workers run from other folders
os.makedirs(OUT_DIR, exist_ok=True)

def main(spark):
    # ---- Spark: load movies ----
    start = time.perf_counter()
    movies = sorted(load_movies_spark(spark, CSV_FILE).collect(), key=lambda t: t[0])
    print(f"Movies loaded: {len(movies)} ({time.perf_counter() - start:.1f} s)")

    # ---- Spark: extract films from the wiki dump, one file per partition ----
    start = time.perf_counter()
   
    sc = spark.sparkContext
    pages = load_wiki_pages(spark, WIKI_FILE)
    n_parts = pages.getNumPartitions()
    rdd = pages.mapPartitionsWithIndex(extract_partition)

    for fname in os.listdir(OUT_DIR):            # leftovers from a crash
        if fname.endswith(".tmp"):
            os.remove(os.path.join(OUT_DIR, fname))

    for attempt in range(1, 6):
        done = {int(fn[5:10]) for fn in os.listdir(OUT_DIR)
                if fn.startswith("part-") and fn.endswith(".jsonl")}
        todo = [i for i in range(n_parts) if i not in done]
        print(f"attempt {attempt}: {len(done)}/{n_parts} done, {len(todo)} to go")
        if not todo:
            break
        try:
            sc.runJob(rdd, lambda it: list(it), todo)
        except Exception as e:
            print("job failed, retrying remaining partitions:", str(e)[:200])

    still_missing = n_parts - len({fn for fn in os.listdir(OUT_DIR) if fn.endswith(".jsonl")})
    if still_missing:
        print(f"WARNING: {still_missing} partitions still missing, results are partial")
    
    
    print(f"Spark extraction took {time.perf_counter() - start:.1f} s")

    # ---- plain Python: load extracted films and join ----
    wiki_recs = list(load_wiki_recs(OUT_DIR))
    print("Wiki film pages:", len(wiki_recs))

    start = time.perf_counter()
    joined = join_with_wiki(movies, wiki_recs)
    matched = [(d, m, w) for d, m, w in joined if w is not None]
    print(f"Join took {time.perf_counter() - start:.3f} s")
    print("Movies matched:          ", len(matched), f"({len(matched) / len(movies):.1%})")
    print("Unique wiki pages joined:", len({w['wiki_title'] for _, _, w in matched}))

    for d, m, w in matched[:30]:
        print(m.get("title"), m.get("year"), "<->", w["wiki_title"], w["year"])

    save_jsonl(joined, OUTPUT_JSONL)
    save_csv(joined, OUTPUT_CSV)





# ---------- runs on Spark workers ----------
def extract_partition(index, pages):
    out = os.path.join(OUT_DIR, f"part-{index:05d}.jsonl")
    if os.path.exists(out):                      # finished in an earlier run, skip it
        for _ in pages:                          # consume input so the JVM can finish writing
            pass
        yield (index, -1)
        return
    tmp, n = out + ".tmp", 0
    with open(tmp, "w", encoding="utf-8") as f:
        for page in pages:
            if "nfobox film" not in page:        # cheap filter before any regex
                continue
            try:
                rec = parse_wiki_page(page)
            except Exception:                    # one bad page must not kill the partition
                continue
            if rec:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                n += 1
    os.replace(tmp, out)                         # file appears only when the partition is complete
    yield (index, n)



# ---------- runs on the driver ----------
def load_wiki_recs(dir_path):
    for p in sorted(glob.glob(os.path.join(dir_path, "part-*.jsonl"))):
        with open(p, encoding="utf-8") as f:
            for line in f:
                yield json.loads(line)


def save_jsonl(joined, path):
    with open(path, "w", encoding="utf-8") as f:
        for doc_id, movie, wiki in joined:
            f.write(json.dumps({"doc_id": doc_id, "movie": movie, "wiki": wiki},
                               ensure_ascii=False) + "\n")
    print(f"Saved {len(joined)} records to {path}")


def save_csv(joined, path):
    movie_cols = list(joined[0][1].keys())
    wiki_keys = []
    for _, _, w in joined:
        if w:
            wiki_keys = [k for k in w.keys() if k != "key"]   # "key" is only the join helper
            break
    wiki_cols = [k if k.startswith("wiki_") else "wiki_" + k for k in wiki_keys]

    def cell(v):
        if v is None:
            return ""
        if isinstance(v, (list, dict)):
            return str(v)
        return v

    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=movie_cols + wiki_cols + ["wiki_matched"])
        writer.writeheader()
        for doc_id, movie, wiki in joined:
            row = {c: cell(movie.get(c)) for c in movie_cols}
            for k, c in zip(wiki_keys, wiki_cols):
                row[c] = cell(wiki.get(k)) if wiki else ""
            row["wiki_matched"] = 1 if wiki else 0
            writer.writerow(row)
    print(f"Saved {len(joined)} rows, {len(movie_cols) + len(wiki_cols) + 1} columns to {path}")



if __name__ == "__main__":
    os.environ["PYSPARK_PYTHON"] = sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

    spark = (SparkSession.builder.appName("MovieWiki").master("local[2, 4]")
             .config("spark.driver.memory", "4g")
             .getOrCreate())
    main(spark)
    spark.stop()
