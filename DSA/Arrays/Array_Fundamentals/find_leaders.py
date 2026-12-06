def find_leaders(arr):
    if not arr:
        return []

    leaders = []
    max_from_right = arr[-1]
    leaders.append(max_from_right)

    for i in range(len(arr) - 2, -1, -1):
        if arr[i] >= max_from_right:
            max_from_right = arr[i]
            leaders.append(max_from_right)

    leaders.reverse()
    return leaders


if __name__ == "__main__":
    nums = [16, 17, 4, 3, 5, 2]
    print("Array:", nums)
    print("Leaders:", find_leaders(nums))
