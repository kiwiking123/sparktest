from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, col

if __name__ == "__main__":
    # Initialize Spark session
    spark = SparkSession.builder.appName("WordCountExample").getOrCreate()

    # Example input text (in real jobs, read from S3, HDFS, or PVC)
    data = [
        "hello world",
        "hello spark",
        "hello kubernetes",
        "spark on kubernetes is cool"
    ]
    df = spark.createDataFrame(data, "string").toDF("line")

    # Split lines into words
    words = df.select(explode(split(col("line"), " ")).alias("word"))

    # Count occurrences
    word_counts = words.groupBy("word").count().orderBy(col("count").desc())

    # Show results
    word_counts.show()

    # Stop Spark session
    spark.stop()

