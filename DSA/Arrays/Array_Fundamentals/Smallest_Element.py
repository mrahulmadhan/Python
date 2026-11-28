def find_smallest(arr):
    if not arr:
        return None

    smallest = arr[0]
    for num in arr[1:]:
        if num < smallest:
            smallest = num
    return smallest


if __name__ == "__main__":
    numbers = [14, 7, 29, 3, 18]
    print("Smallest element:", find_smallest(numbers))
  
