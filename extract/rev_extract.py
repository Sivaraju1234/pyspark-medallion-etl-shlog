from pyspark.sql import SparkSession
import sys, time, logging, os

#creating logger
logging.basicConfig(level = logging.INFO)
logger = logging.getLogger("MyLogger")



def run_extract(input_path, output_path):

    spark = (
        SparkSession.builder
        .appName("ExtractLayer")
        .getOrCreate()
    )
    
#Reading the input CSV file
    logger.info(f"Reading the input file from {input_path}")
    
    #start time
    read_start = time.time()
    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(input_path)
    )
    #end time
    read_end = time.time()
    logger.info(f"Read is completed in {read_end - read_start}seconds")
    
    
    logger.info(f"Writing the output file in the {output_path}")
    #start read time
    write_start = time.time()
    df.write.mode("overwrite").parquet(output_path)
    write_end = time.time()
    
    logger.info(f"Writing is completed in {write_end - write_start}seconds")

    spark.stop()


if __name__ == "__main__":
    run_extract(sys.argv[1], sys.argv[2])