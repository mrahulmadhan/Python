# DSA/Arrays/Array_Fundamentals/Majority_Element.py

def majority_element(nums: list[int]) -> int:
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1

    return candidate


if __name__ == "__main__":
    arr = [2, 2, 1, 1, 1, 2, 2]
    print(f"Array: {arr}")
    print(f"Majority Element: {majority_element(arr)}")
