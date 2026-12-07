def count_pos_neg_zero(arr):
    pos_count = 0
    neg_count = 0
    zero_count = 0

    for num in arr:
        if num > 0:
            pos_count += 1
        elif num < 0:
            neg_count += 1
        else:
            zero_count += 1

    return pos_count, neg_count, zero_count


if __name__ == "__main__":
    nums = [10, -5, 0, 3, -1, 0, 8]
    pos, neg, zero = count_pos_neg_zero(nums)
    print("Array:", nums)
    print(f"Positive: {pos}, Negative: {neg}, Zero: {zero}")
