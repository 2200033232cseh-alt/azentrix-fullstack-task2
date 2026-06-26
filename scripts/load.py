import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("processed_data/users_processed.csv")

engine = create_engine("sqlite:///database/lakehouse.db")

df.to_sql("users", engine, if_exists="replace", index=False)

print("Data loaded into SQLite successfully!")