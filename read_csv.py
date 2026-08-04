import pandas as pd

df = pd.read_csv("employees.csv")
print(df)

print("\nTotal employees:", len(df))
print("Average experience:", df["Experience"].mean())

senior_staff = df[df["Experience"] >= 5]
print("\nSenior staff (5+ years):")
print(senior_staff)