def is_sorted(arr: list[int]) -> bool:
    n = len(arr)
    # An empty or single-element array is always sorted
    if n <= 1:
        return True

    for i in range(1, n):
        if arr[i] < arr[i - 1]:
            return False

    return True


if __name__ == "__main__":
    print(is_sorted([10, 20, 20, 40, 50]))  # Output: True
    print(is_sorted([10, 5, 20, 30]))       # Output: False
