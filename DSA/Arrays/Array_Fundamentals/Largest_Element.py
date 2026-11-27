def find_largest(arr):
    if not arr:
        return None
    largest = arr[0]
    for num in arr[1:]:
        if num > largest:
            largest = num
    return largest