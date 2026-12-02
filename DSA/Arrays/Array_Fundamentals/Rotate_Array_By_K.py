def _reverse(arr: list[int], left: int, right: int) -> None:
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1


def left_rotate_by_k(arr: list[int], k: int) -> list[int]:
    n = len(arr)
    if n <= 1:
        return arr

    k %= n
    if k == 0:
        return arr

    _reverse(arr, 0, k - 1)
    _reverse(arr, k, n - 1)
    _reverse(arr, 0, n - 1)
    return arr


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6, 7]
    print("Left rotated by 3:", left_rotate_by_k(nums, 3))
