# DSA/Arrays/Array_Fundamentals/Move_Zeros_To_End.py

def move_zeros(nums: list[int]) -> list[int]:
    insert_pos = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
            insert_pos += 1

    return nums


if __name__ == "__main__":
    arr = [0, 1, 0, 3, 12]
    print(f"Original: {arr}")
    print(f"Modified: {move_zeros(arr)}")
