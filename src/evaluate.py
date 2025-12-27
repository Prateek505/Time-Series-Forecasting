import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/processed_sales.csv")

plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["sales"], label="Actual Sales")
plt.title("Sales Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.show()
