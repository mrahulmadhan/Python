def max_profit(prices):
    if not prices or len(prices) < 2:
        return 0

    min_price = prices[0]
    best_profit = 0

    for price in prices[1:]:
        current_profit = price - min_price
        if current_profit > best_profit:
            best_profit = current_profit

        if price < min_price:
            min_price = price

    return best_profit


if __name__ == "__main__":
    sample_prices = [7, 1, 5, 3, 6, 4]
    print(f"Prices: {sample_prices}")
    print(f"Maximum Profit: {max_profit(sample_prices)}")

    falling_prices = [7, 6, 4, 3, 1]
    print(f"Prices: {falling_prices}")
    print(f"Maximum Profit: {max_profit(falling_prices)}")
