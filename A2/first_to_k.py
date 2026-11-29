from collections import Counter

def first_to_k(nums, k):
    # count_nums = Counter(nums)
    # for num, frequency in count_nums.items():
    #     if frequency >= k:
    #         return num
    nums_count = {}
    for i in range(len(nums)):
        if nums[i] not in nums_count:
            nums_count[nums[i]] = 1
        else:
            nums_count[nums[i]] += 1
        if nums_count[nums[i]] >= k:
            return nums[i]



def main():
    print(first_to_k([4, 9, 9, 4, 9, 4], 3))  # 9
    print(first_to_k([7, 8], 1))           # 7
    print(first_to_k([4, 9], 2))              # None
    print(first_to_k([], 1))                  # None


if __name__ == "__main__":
    main()