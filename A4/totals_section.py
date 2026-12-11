class NumArray(object):

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        self.total_list = []
        total_num = 0
        idx = 0
        for num in nums:
            self.total_list.append(num + total_num)
            total_num = self.total_list[idx]
            idx += 1

    def sumRange(self, left, right):
        if left == 0:
            return self.total_list[right]
        else:
            return self.total_list[right] - self.total_list[left - 1]

def main():
    arr = NumArray([2, -3, 5, 0, -4])

    print(arr.sumRange(0, 2))  # 4
    print(arr.sumRange(1, 3))  # 2
    print(arr.sumRange(4, 4))  # -4
    print(arr.sumRange(0, 4))  # 0


if __name__ == "__main__":
    main()