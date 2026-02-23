from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, to_date
from pyspark.sql.types import IntegerType
import sys, time, logging, os

#logger initialization
logging.basicConfig(level=logging.INFO)
logger=logging.getLogger("MyLogger")


def apply_dq_checks(df, dq_config):

    # NOT NULL CHECK
    if "not_null" in dq_config:
        for column in dq_config["not_null"]:
            df = df.filter(col(column).isNotNull())

    # UNIQUE CHECK
    if "unique" in dq_config:
        df = df.dropDuplicates(dq_config["unique"])

    return df
    logger.info("Applying the DQ checks is Completed")


def run_transform(input_path, output_path):

    spark = (
        SparkSession.builder
        .appName("TransformLayer")
        .getOrCreate()
    )

    logger.info(f"Reading the Raw input file from {input_path}")
    read_start = time.time()
    df_raw = spark.read.parquet(input_path)
    read_end = time.time()
    
    logger.info(f"Reading the csv file is compled in {read_end - read_start}seconds")

    # Standardization
    df = (
        df_raw
        .withColumn("transaction_id", col("transaction_id").cast(IntegerType()))
        .withColumn("amount", col("amount").cast(IntegerType()))
        .withColumn("transaction_date",
                    to_date(col("transaction_date"), "yyyy-MM-dd"))
    )
    logger.info("Standardization is Completed")

    # DQ CONFIG
    dq_config = {
        "not_null": ["transaction_id", "amount", "transaction_date", "city"],
        "unique": ["transaction_id"]
    }

    #calling the dq checks method
    df_clean = apply_dq_checks(df, dq_config)

    # Aggregation
    logger.info("Applying the Aggregation rules Started")
    df_daily = (
        df_clean
        .groupBy("city", "transaction_date")
        .agg(sum("amount").alias("daily_revenue"))
    )

    logger.info(f"Writing SILVER layer...into {output_path}")
    write_start = time.time()
    df_daily.write.mode("overwrite").parquet(output_path)
    write_end = time.time()

    logger.info(f"Transform completed in {write_end - write_start} seconds")

    spark.stop()


if __name__ == "__main__":
    run_transform(sys.argv[1], sys.argv[2])