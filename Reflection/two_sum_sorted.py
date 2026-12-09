def two_sum_sorted(nums, target):
    i = 0
    j = len(nums) - 1

    while(i < j): 
        total = nums[i] + nums[j]

        if total == target:
            return (i, j)
        if total > target:
            j -= 1
        else:
            i += 1

def main():
    print(two_sum_sorted([1, 3, 4, 6, 10], 9))  # (1, 3)
    print(two_sum_sorted([2, 2, 5], 4))         # (0, 1)
    print(two_sum_sorted([1, 3, 7], 5))        # None
if __name__ == "__main__":
    main()