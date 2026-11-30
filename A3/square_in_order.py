def square_in_order(nums):
    result_list = []
    left_num = 0
    right_num = len(nums) - 1

    while(left_num <= right_num):
        if nums[left_num] * nums[left_num] >= nums[right_num] * nums[right_num]:
            result_list.append(nums[left_num] * nums[left_num])
            left_num += 1
        else:
            result_list.append(nums[right_num] * nums[right_num])
            right_num -= 1
    result_list.reverse()
    return result_list


def main():
    print(square_in_order([-6, -2, 0, 1, 4]))  # [0, 1, 4, 16, 36]
    print(square_in_order([-3, -3, 2]))        # [4, 9, 9]
    print(square_in_order([]))                 # []

if __name__ == "__main__":
    main()