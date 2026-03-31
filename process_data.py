from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Payal_Project").getOrCreate()

# Read CSV
df = spark.read.csv("s3://payal-de-project/raw/sales_data.csv", header=True, inferSchema=True)

print("Data Loaded")  

df.show() 

# Transform
df_clean = df.dropna()
df_final = df_clean.withColumn("total_bill_double", col("total_bill") * 2)

# Write output
df_final.coalesce(1).write.mode("overwrite").parquet("s3://payal-de-project/processed/sales/")

spark.stop()