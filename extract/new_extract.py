from pyspark.sql import SparkSession
import logging
import time
import os

#Creating Logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("MyLogger")

# Get project root dynamically
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Build paths
input_path = os.path.join(PROJECT_ROOT, "raw/sales_csv/transactions.csv")
output_path = os.path.join(PROJECT_ROOT, "/output/bronze/transactions")

spark = (SparkSession.builder
        .appName("Testtime")
        .getOrCreate()
        )

#Logger
logger.info("job started")

#start timing for read
read_start = time.time()

#Read the CSV file
df = spark.read.option("header", True).csv(input_path)

read_end = time.time()
logger.info(f"Read is completed in  {read_end - read_start} seconds")

write_start = time.time()
#We write output as the Parquet files
df.write.mode("overwrite").parquet(output_path)
write_end = time.time()

logger.info(f"Write is completed in  {write_end - read_start} seconds")

logger.info("job finished")

