def find_second_largest(arr: list[int]) -> int | None:
    if len(arr) < 2:
        return None

    largest = float('-inf')
    second_largest = float('-inf')

    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num
        elif largest > num > second_largest:
            second_largest = num

    return second_largest if second_largest != float('-inf') else None

nums = [12, 35, 1, 10, 35, 1]
print(find_second_largest(nums))  # Output: 12
