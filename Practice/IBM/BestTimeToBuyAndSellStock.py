# You are given an array where each element represents the stock price on a particular day.

# Your task is to find the maximum profit you can make by:
# - Buying the stock on one day.
# - Selling it on a later day.
# You can buy and sell only once.

# Example 

# Input:
# N = 6
# 7 1 5 3 6 4

# Output:
# 5

N = int(input("Enter N value: "))
arr = []

for i in range(N):
    value = int(input())
    arr.append(value)

min_price = float("inf")
max_profit = 0
buy_price = 0
sell_price = 0

for i in range(N):
    if arr[i] < min_price:
        min_price = arr[i]
    
    profit = arr[i] - min_price

    if profit > max_profit:
        max_profit = profit
        buy_price = min_price
        sell_price = arr[i]

print("Buy at ",min_price)
print("sell at ", sell_price)
print("profit ", max_profit)
