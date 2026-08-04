import pandas as pd

data = {
    "Name": ["Ali Raza", "Sara Khan", "Bilal Ahmed"],
    "Role": ["Sales Officer", "HR Coordinator", "Operations Assistant"],
    "Experience": [3, 5, 1]
}

df = pd.DataFrame(data)
print(df)

print("\nAverage experience:", df["Experience"].mean())