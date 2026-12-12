# DSA/Arrays/Array_Fundamentals/Max_Consecutive_Ones.py

def find_max_consecutive_ones(nums: list[int]) -> int:
    current_streak = 0
    max_streak = 0

    for num in nums:
        if num == 1:
            current_streak += 1
            if current_streak > max_streak:
                max_streak = current_streak
        else:
            current_streak = 0

    return max_streak


if __name__ == "__main__":
    arr = [1, 1, 0, 1, 1, 1, 0, 1]
    print(f"Array: {arr}")
    print(f"Max Consecutive Ones: {find_max_consecutive_ones(arr)}")
