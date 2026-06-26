import requests
import json
from datetime import datetime

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

data = response.json()

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

filename = f"raw_data/users_raw_{timestamp}.json"

with open(filename, "w") as file:
    json.dump(data, file, indent=4)

print("Raw data saved successfully!")