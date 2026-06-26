import pandas as pd
import glob
import json

latest_file = sorted(glob.glob("raw_data/*.json"))[-1]

with open(latest_file, "r") as file:
    data = json.load(file)

df = pd.DataFrame(data)

df["name"] = df["name"].str.upper()

df["username_length"] = df["username"].apply(len)

df["email_domain"] = df["email"].apply(lambda x: x.split("@")[1])

processed_file = "processed_data/users_processed.csv"

df.to_csv(processed_file, index=False)

print("Processed data saved successfully!")