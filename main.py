prices = [100, 105, 98, 110, 115, 108, 120]
print("Stock Prices:", prices)
highest = max(prices)
lowest = min(prices)
print("Highest Price:", highest)
print("Lowest Price:", lowest)
average = sum(prices) / len(prices)
print("Average Price:", average)
buy_price = prices[0]
sell_price = prices[-1]
profit = sell_price - buy_price
print("Buy Price:", buy_price)
print("Sell Price:", sell_price)
if profit > 0:
    print("Result: PROFIT of", profit)
elif profit < 0:
    print("Result: LOSS of", profit)
else:
    print("Result: NO PROFIT NO LOSS")
last_3_avg = sum(prices[-3:]) / 3
print("Last 3 Days Average:", last_3_avg)
