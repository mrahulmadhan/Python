def left_rotate_by_one(arr: list[int]) -> list[int]:
    n = len(arr)
    if n <= 1:
        return arr

    first = arr[0]
    for i in range(1, n):
        arr[i - 1] = arr[i]
    arr[-1] = first
    return arr


if __name__ == "__main__":
    nums = [10, 20, 30, 40, 50]
    print("Left rotated by 1:", left_rotate_by_one(nums))
