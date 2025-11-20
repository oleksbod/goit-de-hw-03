from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as spark_sum, round, format_number
from pyspark.sql.types import DecimalType

# СЕСІЯ SPARK
spark = SparkSession.builder \
    .appName("GoIT-DE-HW3") \
    .getOrCreate()

# 2. ЗАВАНТАЖЕННЯ CSV
users = spark.read.csv("./data/users.csv", header=True, inferSchema=True)
purchases = spark.read.csv("./data/purchases.csv", header=True, inferSchema=True)
products = spark.read.csv("./data/products.csv", header=True, inferSchema=True)

# етап 1
print("=== Users ===")
users.show(5)
print("=== Purchases ===")
purchases.show(5)
print("=== Products ===")
products.show(5)

# етап 2
users_clean = users.dropna()
purchases_clean = purchases.dropna()
products_clean = products.dropna()

print("=== Users Clean ===")
users_clean.show(5)

print("=== Purchases Clean ===")
purchases_clean.show(5)

print("=== Products Clean ===")
products_clean.show(5)

# JOIN ДАНИХ
# purchases + users + products
df = purchases_clean \
    .join(users_clean, "user_id", "inner") \
    .join(products_clean, "product_id", "inner")

print("=== Joined DF ===")
df.show(5)

# етап 3
category_total = df.withColumn(
    "total_price",
    col("price") * col("quantity")
).groupBy("category") \
 .agg(spark_sum("total_price").alias("category_total")) \
 .withColumn("category_total", round(col("category_total"), 2).cast(DecimalType(10, 2)))

print("=== Category Total ===")
category_total.show()

# етап 4
category_young = df.where((col("age") >= 18) & (col("age") <= 25)) \
    .withColumn("total_price", col("price") * col("quantity")) \
    .groupBy("category") \
    .agg(spark_sum("total_price").alias("total_18_25")) \
    .withColumn("total_18_25", round(col("total_18_25"), 2).cast(DecimalType(10, 2)))

print("=== Category Total (Age 18-25) ===")
category_young.show()

# етап 5
total_18_25_all = df.where((col("age") >= 18) & (col("age") <= 25)) \
    .withColumn("total_price", col("price") * col("quantity")) \
    .agg(spark_sum("total_price").alias("total_all_18_25")) \
    .collect()[0]["total_all_18_25"]

share = category_young.withColumn(
    "percentage_value",
    round((col("total_18_25") / total_18_25_all) * 100, 2).cast(DecimalType(38, 2))
).withColumn(
    "percentage",
    format_number(col("percentage_value"), 2)
).select("category", "total_18_25", "percentage", "percentage_value")

print("=== Share of 18-25 % ===")
share.select("category", "total_18_25", "percentage").show()

# етап 6
top3 = share.orderBy(col("percentage_value").desc()).limit(3).select("category", "total_18_25", "percentage")

print("=== TOP 3 Categories (18-25 %) ===")
top3.show()

spark.stop()
