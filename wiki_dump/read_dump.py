# 1. Reading the dump
# each </page>-terminated chunk -> one RDD element
def load_wiki_pages(spark, path):
    rdd = spark.sparkContext.newAPIHadoopFile(
        path,
        "org.apache.hadoop.mapreduce.lib.input.TextInputFormat",
        "org.apache.hadoop.io.LongWritable",
        "org.apache.hadoop.io.Text",
        conf={"textinputformat.record.delimiter": "</page>"},
    )
    return rdd.map(lambda kv: kv[1])