import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("alphabet_stock_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

filtered = df[(df["Date"] >= "2023-01-01") & (df["Date"] <= "2023-01-10")]

plt.plot(filtered["Date"], filtered["Close"])
plt.title("Alphabet Stock Closing Price")
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.xticks(rotation=45)
plt.show()
