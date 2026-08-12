from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, datediff, current_date, when

spark = SparkSession.builder.appName("CustomerChurnPipeline").getOrCreate()
BASE = "data/raw"

customers = spark.read.option("header", True).option("inferSchema", True).csv(f"{BASE}/customers.csv")
usage = spark.read.option("header", True).option("inferSchema", True).csv(f"{BASE}/usage.csv")
churn = spark.read.option("header", True).option("inferSchema", True).csv(f"{BASE}/churn.csv")

customers = customers.withColumn("signup_date", to_date("signup_date"))
customers = customers.dropDuplicates(["customer_id"])
usage = usage.dropDuplicates(["customer_id", "month"])
churn = churn.dropDuplicates(["customer_id"])

features = (
    customers
    .join(usage, "customer_id", "left")
    .join(churn, "customer_id", "left")
    .withColumn("tenure_days", datediff(current_date(), col("signup_date")))
    .withColumn("risk_flag", when(
        (col("churned") == 1) |
        ((col("usage_hours") < 10) & (col("support_tickets") >= 5)),
        "High"
    ).otherwise("Low"))
)

features.write.mode("overwrite").option("header", True).csv("data/output/customer_features")

spark.stop()
