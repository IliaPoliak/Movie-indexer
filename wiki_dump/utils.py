import ast

def load_movies_spark(spark, filename):
    df = (
        spark.read
        .option("header", True)
        .option("multiLine", True)
        .option("quote", '"')
        .option("escape", '"')
        .option("encoding", "UTF-8")
        .csv(filename)
    )
    df = df.toDF(*[c.lstrip("\ufeff") for c in df.columns])

    def parse_item(item):
        doc_id, row = item
        movie = row.asDict()
        for field in STRUCTURED_FIELDS:
            movie[field] = parse_structured(movie.get(field) or "")
        return (doc_id, movie)

    return (
        df.rdd
        .zipWithIndex()                              # (row, idx) in file order
        .map(lambda p: (p[1], p[0]))                 # (doc_id, row)
        .repartition(spark.sparkContext.defaultParallelism)  # spread the parsing
        .map(parse_item)
    )


STRUCTURED_FIELDS = {
    "genres",
    "top_crew",
    "top_cast",
    "all_crew",
    "all_cast",
}

def parse_structured(value):
    """
    Parse list/dict values stored as Python literals or JSON.
    Remove ids from indexed data
    """
    if not value:
        return []

    result = ast.literal_eval(value)

    if all(isinstance(item, dict) for item in result):
        for i, item in enumerate(result):
            result[i] = {
                "name": item["name"],
                "role": item["role"]
            }
    
    return result
