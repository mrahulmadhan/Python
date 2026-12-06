def intersection_of_sorted_arrays(arr1, arr2):
    i, j = 0, 0
    intersection = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            i += 1
        elif arr2[j] < arr1[i]:
            j += 1
        else:
            if not intersection or intersection[-1] != arr1[i]:
                intersection.append(arr1[i])
            i += 1
            j += 1

    return intersection


if __name__ == "__main__":
    a = [1, 2, 2, 3, 4, 5]
    b = [2, 2, 4, 6]
    print("Array 1:", a)
    print("Array 2:", b)
    print("Intersection:", intersection_of_sorted_arrays(a, b))
