import pandas as pd

n = int(input())
rows = []
for _ in range(n):
    name, m1, m2, m3, att = input().split()
    rows.append({
        "name": name,
        "mark1": int(m1),
        "mark2": int(m2),
        "mark3": int(m3),
        "attendance": int(att),
    })

df = pd.DataFrame(rows)

# Unrounded average of the three subjects
df["average"] = (df["mark1"] + df["mark2"] + df["mark3"]) / 3

# Pass only if every subject is at least 40 and attendance is at least 75
df["result"] = (
    (df["mark1"] >= 40) & (df["mark2"] >= 40) & (df["mark3"] >= 40)
    & (df["attendance"] >= 75)
).map({True: "Pass", False: "Fail"})

print(f"Class average: {df['average'].mean():.2f}")

# idxmax returns the first row on ties, so the earliest student in input wins
topper = df.loc[df["average"].idxmax()]
print(f"Topper: {topper['name']} {topper['average']:.2f}")

passed = (df["result"] == "Pass").sum()
print("Students passed:", passed)

failed = df.loc[df["result"] == "Fail", "name"].tolist()
print("Failed students:", ", ".join(failed) if failed else "None")

df.to_csv("student_report.csv", index=False)
