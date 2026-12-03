#Run "pip install yfinance" in a terminal

import yfinance as yf
print("which ticker would you like to look at?")
stocks = input("Examples: GOOGL, NVDA, MU, AMD: ")
      

stock = yf.Ticker(stocks)
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print(stocks + " Current Price:", current_price)