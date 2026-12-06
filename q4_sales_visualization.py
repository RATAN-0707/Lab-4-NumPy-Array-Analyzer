import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save charts without opening a window
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
rows = []
for _ in range(n):
    label, sales = input().split()
    rows.append({"label": label, "sales": float(sales)})

df = pd.DataFrame(rows)

# Total and highest sales (idxmax returns the first record when values tie)
total = df["sales"].sum()
top = df.loc[df["sales"].idxmax()]
print(f"Total sales: {total:.2f}")
print(f"Highest sales label: {top['label']} {top['sales']:.2f}")

# Keep the input order for both charts
order = list(dict.fromkeys(df["label"]))

# Matplotlib line chart
plt.figure(figsize=(8, 5))
plt.plot(df["label"], df["sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_line.png", bbox_inches="tight")
plt.close()

# Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(x="label", y="sales", data=df, order=order)
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_bar.png", bbox_inches="tight")
plt.close()
