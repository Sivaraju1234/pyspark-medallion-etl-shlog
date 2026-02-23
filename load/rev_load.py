from pyspark.sql import SparkSession
import sys, time, os, logging

#logger setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("MyLogger")

def run_load(input_path, output_path):

    spark = (
        SparkSession.builder
        .appName("LoadLayer")
        .getOrCreate()
    )
    
    
    logger.info(f"Reading SILVER data...from {input_path}")
    read_start = time.time()
    df = spark.read.parquet(input_path)
    read_end = time.time()
    
    logger.info(f"Reading the SILVER data... form{read_end - read_start}")
    
    count_start = time.time()
    logger.info(f"Records to load: {df.count()}")
    count_end = time.time()
    
    logger.info(f"Records count : {count_end - count_start} seconds")

    logger.info(f"Writing GOLD layer...{input_path}")
    write_start = time.time()                
    df.write.mode("overwrite").parquet(output_path)
    write_end = time.time()
    logger.info(f"Golde layer is completed in {write_end - write_start} seconds")

    spark.stop()


if __name__ == "__main__":
    run_load(sys.argv[1], sys.argv[2])