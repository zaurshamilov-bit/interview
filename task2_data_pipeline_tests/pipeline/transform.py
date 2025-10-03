
from typing import Literal

def transform(df, countries_df, engine: Literal["spark","pandas"]="spark"):
    if engine == "spark":
        from pyspark.sql import functions as F

        df2 = (df
            .filter(df.country.isNotNull())
            .filter(df.amount > 0)
            .withColumn("event_date", F.to_date("timestamp"))
        )
        df2 = (df2.join(countries_df, df2.country == countries_df.code, "left")
               .select("event_id","user_id","country","name","event_date","amount")
               .withColumnRenamed("name","country_name"))
        return df2
    else:
        import pandas as pd
        df = df.dropna(subset=["country"])
        df = df[df["amount"] > 0]
        df["event_date"] = pd.to_datetime(df["timestamp"], utc=True).dt.date
        df = df.merge(countries_df, left_on="country", right_on="code", how="left")
        df = df[["event_id","user_id","country","name","event_date","amount"]].rename(columns={"name":"country_name"})
        return df
