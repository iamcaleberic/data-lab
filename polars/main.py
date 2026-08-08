import polars as pl
import datetime as dt

def main():

    df_csv = pl.read_csv("dataset.csv")
    print(df_csv)

    result = df_csv.filter(
        pl.col("country").str.contains("Ukraine"),
    )
    print(result)

if __name__ == "__main__":
    main()
