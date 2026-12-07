def find_duplicates(arr):
    freq = {}
    duplicates = []

    for num in arr:
        freq[num] = freq.get(num, 0) + 1

    for num, count in freq.items():
        if count > 1:
            duplicates.append(num)

    return duplicates


if __name__ == "__main__":
    nums = [4, 3, 2, 7, 8, 2, 3, 1]
    print("Array:", nums)
    print("Duplicate Elements:", find_duplicates(nums))
