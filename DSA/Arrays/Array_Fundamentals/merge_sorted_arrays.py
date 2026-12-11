def merge_sorted_arrays(nums1: list[int], m: int, nums2: list[int], n: int) -> list[int]:
    i = m - 1      # Last valid element in nums1
    j = n - 1      # Last element in nums2
    k = m + n - 1  # Last index of nums1

    while i >= 0 and j >= 0:
        if nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1

    while j >= 0:
        nums1[k] = nums2[j]
        j -= 1
        k -= 1

    return nums1


if __name__ == "__main__":
    arr1 = [1, 3, 5, 0, 0, 0]
    arr2 = [2, 4, 6]
    print(f"Merged: {merge_sorted_arrays(arr1, 3, arr2, 3)}")
