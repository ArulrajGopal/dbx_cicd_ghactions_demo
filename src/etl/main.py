"""Job entry point. The environment is never hard-coded; the catalog arrives as a parameter (Point 3)."""

import argparse

from pyspark.sql import SparkSession

from transformations import clean_orders


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalog", required=True)
    args = parser.parse_args()

    spark = SparkSession.builder.getOrCreate()
    raw = spark.read.table(f"{args.catalog}.raw.orders")
    clean_orders(raw).write.mode("overwrite").saveAsTable(f"{args.catalog}.silver.orders")


if __name__ == "__main__":
    main()
