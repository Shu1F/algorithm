def keep_in_range(nums, low, high):
    if not nums: return 0
    idx = 0
    num_idx = 0

    while(num_idx < len(nums)):
        if nums[num_idx] >= low and nums[num_idx] <= high:
            nums[idx] = nums[num_idx]
            idx += 1
        num_idx += 1
    return idx

            



def main():
    cases = [
        ([7, -2, 3, 3, 5, 2, 9], 2, 5, [3, 3, 5, 2]),
        ([8, 9], 1, 5, []),
        ([-1, 0, 1], -1, 1, [-1, 0, 1]),
        ([0, -1, 0, 1], 0, 0, [0, 0]),
        ([], 1, 5, []),
    ]

    for nums, low, high, expected in cases:
        original = nums.copy()
        k = keep_in_range(nums, low, high)

        assert k == len(expected), f"入力 {original} で k={k}"
        assert nums[:k] == expected, f"入力 {original} で先頭が {nums[:k]}"
        assert len(nums) == len(original), f"入力 {original} の長さが変わりました"

    print("すべてのテストに通りました")


if __name__ == "__main__":
    main()