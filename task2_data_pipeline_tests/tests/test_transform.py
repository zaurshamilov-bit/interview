
import os
import pytest

ENGINE = os.getenv("ENGINE", "spark")

@pytest.mark.skipif(ENGINE!="spark", reason="only spark here")
def test_count_after_transform_spark(spark):
    from pipeline.transform import transform
    df = spark.read.option("header", True).option("inferSchema", True).csv("data/input/events_day1.csv")
    countries = spark.read.option("header", True).option("inferSchema", True).csv("data/ref/countries.csv")
    out = transform(df, countries, "spark")
    assert out.count() == 2  # жёстко захардкожено

def test_exact_rows_order_pandas():
    import pandas as pd
    from pipeline.transform import transform
    df = pd.read_csv("data/input/events_day2.csv")
    countries = pd.read_csv("data/ref/countries.csv")
    out = transform(df, countries, "pandas")
    got = out.to_csv(index=False)
    expected = """event_id,user_id,country,country_name,event_date,amount
5,13,CH,Switzerland,2025-01-02,7.5
6,11,DE,Germany,2025-01-02,12.0
"""
    assert got == expected  # сравнение текста CSV: зависит от порядка и форматирования
