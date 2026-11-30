def find_second_smallest(arr):
    if len(arr) < 2:
        return None

    smallest = float('inf')
    second_smallest = float('inf')

    for num in arr:
        if num < smallest:
            second_smallest = smallest
            smallest = num
        elif num < second_smallest and num != smallest:
            second_smallest = num

    return second_smallest if second_smallest != float('inf') else None


if __name__ == "__main__":
    sample_1 = [12, 35, 1, 10, 34, 1]
    print(f"Array: {sample_1} -> Second Smallest: {find_second_smallest(sample_1)}")

    sample_2 = [5, 5, 5]
    print(f"Array: {sample_2} -> Second Smallest: {find_second_smallest(sample_2)}")
