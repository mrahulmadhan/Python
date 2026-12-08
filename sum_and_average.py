def sum_and_average(arr):
    if not arr:
        return 0, 0.0

    total = 0
    for num in arr:
        total += num

    average = total / len(arr)
    return total, average


if __name__ == "__main__":
    nums = [10, 20, 30, 40, 50]
    total_sum, avg = sum_and_average(nums)
    print("Array:", nums)
    print(f"Sum: {total_sum}, Average: {avg}")
