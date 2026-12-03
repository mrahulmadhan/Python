def linear_search(arr: list[int], target: int) -> int:
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1


if __name__ == "__main__":
    nums = [10, 25, 30, 45, 50]
    target_val = 30
    result = linear_search(nums, target_val)
    print(f"Array: {nums}")
    print(f"Target {target_val} found at index: {result}")
