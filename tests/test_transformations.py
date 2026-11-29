"""Unit tests that run on a local Spark session, no Databricks cluster needed (Point 2)."""

import pytest
from pyspark.sql import SparkSession

from transformations import clean_orders

COLUMNS = ["order_id", "customer_id"]


@pytest.fixture(scope="session")
def spark():
    session = (
        SparkSession.builder.master("local[1]")
        .appName("tests")
        .config("spark.driver.extraJavaOptions", "--add-opens=java.base/javax.security.auth=ALL-UNNAMED")
        .config("spark.executor.extraJavaOptions", "--add-opens=java.base/javax.security.auth=ALL-UNNAMED")
        .getOrCreate()
    )
    yield session
    session.stop()


def test_removes_null_keys(spark):
    df = spark.createDataFrame([(1, "A"), (2, None)], COLUMNS)
    assert clean_orders(df).count() == 1


def test_removes_duplicates(spark):
    df = spark.createDataFrame([(1, "A"), (1, "A")], COLUMNS)
    assert clean_orders(df).count() == 1


def test_adds_load_timestamp(spark):
    df = spark.createDataFrame([(1, "A")], COLUMNS)
    assert "loaded_at" in clean_orders(df).columns
