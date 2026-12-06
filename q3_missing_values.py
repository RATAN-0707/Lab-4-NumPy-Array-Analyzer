import pandas as pd

n = int(input())
rows = []
for _ in range(n):
    category, value = input().split()
    rows.append({"category": category, "value": value})

df = pd.DataFrame(rows)

# Convert to numbers; "NA" (and anything non-numeric) becomes a missing value
df["value"] = pd.to_numeric(df["value"], errors="coerce")

missing_count = int(df["value"].isna().sum())

# Fill each missing value with the mean of its category
df["value"] = df["value"].fillna(df.groupby("category")["value"].transform("mean"))

print("Missing values filled:", missing_count)

averages = df.groupby("category")["value"].mean().sort_index()
for category, avg in averages.items():
    print(category, f"{avg:.2f}")

df.to_csv("cleaned_data.csv", index=False)
