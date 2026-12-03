def move_zeros_to_end(arr: list[int]) -> list[int]:
    j = 0  # Pointer for the next non-zero placement
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[i], arr[j] = arr[j], arr[i]
            j += 1
    return arr


if __name__ == "__main__":
    nums = [0, 1, 0, 3, 12]
    print("Original:", nums)
    print("After moving zeros:", move_zeros_to_end(nums))
