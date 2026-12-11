# DSA/Arrays/Array_Fundamentals/Best_Time_To_Buy_And_Sell_Stock.py

def max_profit(prices: list[int]) -> int:
    if not prices:
        return 0

    min_price = prices[0]
    best_profit = 0

    for price in prices[1:]:
        if price < min_price:
            min_price = price
        else:
            best_profit = max(best_profit, price - min_price)

    return best_profit


if __name__ == "__main__":
    prices = [7, 1, 5, 3, 6, 4]
    print(f"Prices: {prices}")
    print(f"Maximum Profit: {max_profit(prices)}")
