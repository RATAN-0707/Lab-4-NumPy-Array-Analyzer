import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save the chart without opening a window
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
rows = []
for _ in range(n):
    product, category, quantity, price = input().split()
    quantity = int(quantity)
    price = float(price)
    rows.append({
        "product": product,
        "category": category,
        "quantity": quantity,
        "price": price,
        "revenue": quantity * price,
    })

df = pd.DataFrame(rows)

print(f"Total revenue: {df['revenue'].sum():.2f}")

# Highest product revenue; ties go to the alphabetically first product
product_totals = df.groupby("product")["revenue"].sum().reset_index()
product_totals = product_totals.sort_values(by=["revenue", "product"], ascending=[False, True])
top = product_totals.iloc[0]
print(f"Highest revenue product: {top['product']} {top['revenue']:.2f}")

# Category revenue in alphabetical order
category_totals = df.groupby("category")["revenue"].sum().reset_index()
category_totals = category_totals.sort_values("category")

print("Category revenue:")
for _, row in category_totals.iterrows():
    print(f"{row['category']} {row['revenue']:.2f}")

category_totals.round(2).to_csv("category_report.csv", index=False)

# Seaborn bar chart of category revenue
plt.figure(figsize=(8, 5))
sns.barplot(x="category", y="revenue", data=category_totals)
plt.title("Category Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.savefig("category_sales.png", bbox_inches="tight")
plt.close()
