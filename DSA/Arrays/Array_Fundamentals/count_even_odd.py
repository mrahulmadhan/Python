def count_even_odd(arr):
    even_count = 0
    odd_count = 0

    for num in arr:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    return even_count, odd_count


if __name__ == "__main__":
    nums = [12, 7, 9, 24, 3, 10]
    evens, odds = count_even_odd(nums)
    print("Array:", nums)
    print(f"Even count: {evens}, Odd count: {odds}")
