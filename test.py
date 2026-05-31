from pyspark.sql import SparkSession

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("GitHub-PySpark-Setup-Check") \
    .master("local[*]") \
    .getOrCreate()

# Verify Connection
print(f"Spark Version: {spark.version}")

# End Session
spark.stop()
