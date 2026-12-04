def find_union(arr1: list[int], arr2: list[int]) -> list[int]:
    i, j = 0, 0
    n, m = len(arr1), len(arr2)
    union = []

    while i < n and j < m:
        if arr1[i] <= arr2[j]:
            if not union or union[-1] != arr1[i]:
                union.append(arr1[i])
            i += 1
        else:
            if not union or union[-1] != arr2[j]:
                union.append(arr2[j])
            j += 1

    while i < n:
        if not union or union[-1] != arr1[i]:
            union.append(arr1[i])
        i += 1

    while j < m:
        if not union or union[-1] != arr2[j]:
            union.append(arr2[j])
        j += 1

    return union


if __name__ == "__main__":
    a1 = [1, 2, 2, 3, 4, 5]
    a2 = [2, 3, 4, 4, 5, 6]
    print("Union:", find_union(a1, a2))  # Output: [1, 2, 3, 4, 5, 6]
