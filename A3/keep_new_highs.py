def keep_new_highs(nums):
    if not nums: return 0
    i = 0
    j = 1

    while(j < len(nums)):
        if nums[i] < nums[j]:
            i += 1
            nums[i] = nums[j]
        j += 1

    return i + 1

def main():
    cases = [
        ([4, 4, 2, 6, 5, 6, 9], [4, 6, 9]),
        ([-5, -3, -4, -1], [-5, -3, -1]),
        ([7, 4, 1], [7]),
        ([3], [3]),
        ([], []),
    ]

    for nums, expected in cases:
        original = nums.copy()
        k = keep_new_highs(nums)

        assert k == len(expected), f"入力 {original} で k={k}"
        assert nums[:k] == expected, f"入力 {original} で先頭が {nums[:k]}"
        assert len(nums) == len(original), f"入力 {original} の長さが変わりました"

    print("すべてのテストに通りました")


if __name__ == "__main__":
    main()