import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. Load NBA data
# -----------------------------
file_path = "data/raw/database_24_25.csv"
df = pd.read_csv(file_path)

print("Data loaded successfully")
print(df.head())

# -----------------------------
# 2. Basic data cleaning
# -----------------------------
# Keep only useful columns if they exist
required_columns = ["Player", "PTS", "AST", "REB"]

existing_columns = [col for col in required_columns if col in df.columns]
df = df[existing_columns]

df = df.dropna()

print("Data cleaned successfully")

# -----------------------------
# 3. Analysis: Top 10 scorers
# -----------------------------
top_scorers = df.sort_values(by="PTS", ascending=False).head(10)

# Save report
top_scorers.to_csv("reports/top_10_scorers.csv", index=False)

# -----------------------------
# 4. Visualization
# -----------------------------
plt.figure(figsize=(10, 5))
plt.bar(top_scorers["Player"], top_scorers["PTS"])
plt.xticks(rotation=45, ha="right")
plt.xlabel("Player")
plt.ylabel("Points")
plt.title("Top 10 NBA Scorers (Season 24/25)")
plt.tight_layout()
plt.savefig("reports/top_10_scorers.png")

print("Report and visualization generated successfully")
