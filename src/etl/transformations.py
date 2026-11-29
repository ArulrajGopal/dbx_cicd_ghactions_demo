"""Business logic for the orders ETL, kept free of I/O so it can be unit tested (Point 2)."""

from pyspark.sql import DataFrame
from pyspark.sql import functions as F


def clean_orders(df: DataFrame) -> DataFrame:
    """Drop rows with missing keys, remove duplicate orders and add a load timestamp."""
    return (
        df.dropna(subset=["order_id", "customer_id"])
        .dropDuplicates(["order_id"])
        .withColumn("loaded_at", F.current_timestamp())
    )
