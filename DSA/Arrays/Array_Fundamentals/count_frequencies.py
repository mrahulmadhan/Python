def count_frequencies(arr):
    freq_map = {}
    for num in arr:
        if num in freq_map:
            freq_map[num] += 1
        else:
            freq_map[num] = 1
    return freq_map

if __name__ == "__main__":
    nums = [10, 5, 10, 15, 10, 5]
    frequencies = count_frequencies(nums)
    
    for element, count in frequencies.items():
        print(f"{element} appears {count} time(s)")
