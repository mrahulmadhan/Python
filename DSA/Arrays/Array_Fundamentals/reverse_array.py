def reverse_array(arr: list[int]) -> list[int]:
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr


if __name__ == "__main__":
    print(reverse_array([10, 20, 30, 40, 50]))  # Output: [50, 40, 30, 20, 10]
    print(reverse_array([1, 2, 3, 4]))          # Output: [4, 3, 2, 1]
