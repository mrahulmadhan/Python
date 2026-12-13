# File: Rearrange_By_Sign.py
# Topic: Array Fundamentals
# Time Complexity: O(n)
# Space Complexity: O(n)


def rearrange_by_sign(arr):
    n = len(arr)
    result = [0] * n
    pos_index = 0
    neg_index = 1

    for num in arr:
        if num >= 0:
            result[pos_index] = num
            pos_index += 2
        else:
            result[neg_index] = num
            neg_index += 2

    return result


if __name__ == "__main__":
    numbers = [3, 1, -2, -5, 2, -4]
    print("Original Array:", numbers)
    print("Rearranged Array:", rearrange_by_sign(numbers))
