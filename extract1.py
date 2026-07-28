from pyspark.sql import SparkSession
import os

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("ExtractJob") \
    .master("local[*]") \
    .getOrCreate()

df = spark.read.csv('P2M3_suryani_noviana_data_raw.csv', header=True, inferSchema=True)
df.show(5)

os.makedirs('data', exist_ok=True)
df.coalesce(1).write.csv('data/raw_csv', header=True, mode='overwrite')

