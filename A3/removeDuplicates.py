class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i = 0
        j = 1
        while(j < len(nums)):
            if nums[i] != nums[j]:
                i += 1
                nums[i] = nums[j]
            j += 1
        return i + 1

def main():
    cases = [
        ([1, 1, 2], [1, 2]),
        ([-2, -2, 0, 3, 3], [-2, 0, 3]),
        ([5, 5, 5], [5]),
        ([7], [7]),
    ]

    for nums, expected in cases:
        original = nums.copy()
        k = Solution().removeDuplicates(nums)

        assert k == len(expected), (
            f"入力 {original} の戻り値は {k}、期待値は {len(expected)}"
        )
        assert nums[:k] == expected, (
            f"入力 {original} の更新結果は {nums[:k]}、期待値は {expected}"
        )

    print("すべてのテストに通りました")


if __name__ == "__main__":
    main()