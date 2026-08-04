import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

plt.bar(df["Name"], df["Experience"])
plt.xlabel("Employee")
plt.ylabel("Years of Experience")
plt.title("Employee Experience Overview")
plt.savefig("experience_chart.png")

print("Chart saved as experience_chart.png")