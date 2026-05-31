import pandas as pd

data = {
    "Age": [25, 35, 45, 55],
    "Balance": [1000, 3000, 5000, 7000],
    "Exited": [0, 0, 1, 1]
}

df = pd.DataFrame(data)

print(df)

print("\nFeatures:")
print(df[["Age", "Balance"]])

print("\nTarget:")
print(df["Exited"])