def find_single_number(arr):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1

    for num, count in freq.items():
        if count == 1:
            return num
    return None


if __name__ == "__main__":
    nums = [4, 1, 2, 1, 2]
    print("Array:", nums)
    print("Single Number:", find_single_number(nums))
