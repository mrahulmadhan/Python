def find_intersection(arr1, arr2):
    i, j = 0, 0
    n, m = len(arr1), len(arr2)
    intersection = []
    
    while i < n and j < m:
        if arr1[i] < arr2[j]:
            i += 1
        elif arr2[j] < arr1[i]:
            j += 1
        else:
            # Avoid adding duplicate elements to the result
            if not intersection or intersection[-1] != arr1[i]:
                intersection.append(arr1[i])
            i += 1
            j += 1
            
    return intersection

if __name__ == "__main__":
    a = [1, 2, 2, 3, 4, 5, 6]
    b = [2, 2, 4, 6, 6, 8]
    print("Intersection:", find_intersection(a, b))
