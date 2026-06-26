import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("processed_data/users_processed.csv")

domain_counts = df["email_domain"].value_counts()

plt.figure(figsize=(8,5))

domain_counts.plot(kind="bar")

plt.title("Email Domain Distribution")

plt.xlabel("Domain")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("dashboard/domain_chart.png")

print("Dashboard chart created successfully!")