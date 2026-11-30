def two_sum_sorted(nums, target):
    i = 0
    j = len(nums) - 1

    while (i < j):
        if nums[i] + nums[j] == target:
            return (i, j)
        elif nums[i] + nums[j] >= target:
            j -= 1
        elif nums[i] + nums[j] <= target:
            i += 1
    return None

def main():
    print(two_sum_sorted([1, 3, 4, 6, 10], 9))  # (1, 3)
    print(two_sum_sorted([2, 2, 5], 4))         # (0, 1)
    print(two_sum_sorted([1, 3, 7], 5))         # None

if __name__ == "__main__":
    main()