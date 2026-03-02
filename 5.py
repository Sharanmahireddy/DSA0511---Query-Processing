import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("alphabet_stock_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

filtered = df[(df["Date"] >= "2023-01-01") & (df["Date"] <= "2023-01-10")]

plt.bar(filtered["Date"], filtered["Volume"])
plt.title("Alphabet Trading Volume")
plt.xlabel("Date")
plt.ylabel("Volume")
plt.xticks(rotation=45)
plt.show()
