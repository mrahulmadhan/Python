def longest_subarray_sum_k(nums: list[int], k: int) -> int:
    prefix_index = {}  # prefix_sum -> earliest index
    current_sum = 0
    max_len = 0

    for i, num in enumerate(nums):
        current_sum += num

        if current_sum == k:
            max_len = i + 1

        remainder = current_sum - k
        if remainder in prefix_index:
            max_len = max(max_len, i - prefix_index[remainder])

        if current_sum not in prefix_index:
            prefix_index[current_sum] = i

    return max_len


if __name__ == "__main__":
    arr = [10, 5, 2, 7, 1, -10]
    k = 15
    result = longest_subarray_sum_k(arr, k)
    print(f"Array: {arr}, Target Sum: {k}")
    print(f"Longest Subarray Length: {result}")
