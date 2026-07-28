from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, lit, least
from pyspark.sql.types import DateType
import os

spark = SparkSession.builder \
    .appName("TransformJob") \
    .master("local[*]") \
    .getOrCreate()

# Baca hasil extract 
df = spark.read.csv('raw_csv.csv', header=True, inferSchema=True)
print("Data sebelum transform:")
df.show(5)

# Transform
#ganti tipe data date ke datetime
df = df.withColumn('Date', col('Date').cast(DateType()))

#kolom Date: dropna
df = df.dropna(subset=['Date'])

#isi null pakai median
numeric_cols = ['Units Sold', 'Price', 'Revenue', 'Discount', 'Units Returned']
for c in numeric_cols:
    if c in df.columns:
        median_val = df.approxQuantile(c, [0.5], 0.01)[0]
        df = df.na.fill({c: median_val})
        print(f"Median {c}: {round(median_val, 2)}")

# CAPPING OUTLIER PAKE IQR
for c in numeric_cols:
    if c in df.columns:
        q1, q3 = df.approxQuantile(c, [0.25, 0.75], 0.01)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        print(f"{c} -> Lower:{round(lower,2)} Upper:{round(upper,2)}")

        df = df.withColumn(
            c,
            when(col(c) > upper, lit(upper))
          .when(col(c) < lower, lit(lower))
          .otherwise(col(c))
        )

# handling value
cols_no_minus = ['Price', 'Revenue', 'Units Sold', 'Units Returned', 'Discount']
for c in cols_no_minus:
    df = df.withColumn(c, when(col(c) < 0, lit(0)).otherwise(col(c)))

df = df.withColumn('Units Returned', least(col('Units Returned'), col('Units Sold')))

q99_discount = df.approxQuantile('Discount', [0.99], 0.01)[0]
df = df.withColumn('Discount', when(col('Discount') > q99_discount, lit(q99_discount)).otherwise(col('Discount')))
print(f"Batas atas Discount 99%: {round(q99_discount, 2)}")

#hapus semua baris yg duplikat
df = df.dropDuplicates()

print("Data sesudah transform:")
df.show(5)

# Simpan hasil transform
os.makedirs('transform', exist_ok=True)
df.coalesce(1).write.csv('transform', header=True, mode='overwrite')


