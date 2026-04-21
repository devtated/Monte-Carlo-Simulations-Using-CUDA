import yfinance as yf
import pandas as pd

SYMBOL = "AAPL" #stock symbol
# "AAPL", "META", "MSFT", "AMZN", "GOOGL", "NVDA", "TSLA"

df = yf.download(SYMBOL, period="1y", interval="1d") #duration #one dp is 1d

df = df[['Close']].reset_index() #reindex

df.columns = ['Date', 'Close'] # clean; we require only these two for monte carlo

df.to_csv("input_data.csv", index=False)

print("Clean data saved to input_data.csv")