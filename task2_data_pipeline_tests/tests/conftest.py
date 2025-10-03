
import pytest

def pytest_addoption(parser):
    parser.addoption("--engine", action="store", default=None, help="Override ENGINE env")

@pytest.fixture(scope="session")
def spark():
    try:
        from pyspark.sql import SparkSession
    except Exception:
        pytest.skip("PySpark не установлен")
    spark = (SparkSession.builder
             .appName("tests")
             .master("local[2]")
             .getOrCreate())
    yield spark
    spark.stop()
