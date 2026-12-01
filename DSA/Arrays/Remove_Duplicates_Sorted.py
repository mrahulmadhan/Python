def remove_duplicates(arr: list[int]) -> int:
    if not arr:
        return 0

    i = 0  # Slow pointer for unique elements
    for j in range(1, len(arr)):
        if arr[j] != arr[i]:
            i += 1
            arr[i] = arr[j]

    return i + 1


if __name__ == "__main__":
    nums = [1, 1, 2, 2, 2, 3, 3]
    k = remove_duplicates(nums)
    print(f"Unique count: {k}, Modified array: {nums[:k]}")
    # Output: Unique count: 3, Modified array: [1, 2, 3]
