def reCheckPalidrome(str, left, right):
    while right > left:
        if str[left] != str[right]:
            return False
        left += 1
        right -= 1
    return True

def first_same_value(readings, idx):
    value = readings[idx]
    while idx > 0 and readings[idx - 1] == value:
        idx -= 1
    return idx

def first_removal_for_mirror(readings):
    if not readings:
        return -1
    
    left_idx = 0
    right_idx = len(readings) - 1

    while left_idx < right_idx and readings[left_idx] == readings[right_idx]:
        left_idx += 1
        right_idx -= 1

    if left_idx >= right_idx:
        return first_same_value(readings, left_idx)
    
    if reCheckPalidrome(readings, left_idx + 1, right_idx):
        return first_same_value(readings, left_idx)
    
    if reCheckPalidrome(readings, left_idx, right_idx - 1):
        return right_idx
    
    return -1
        


def main():
    # print(first_removal_for_mirror([1, 2, 2, 1, 1]))     # 3
    print(first_removal_for_mirror([4, 4, 9, 8, 9, 4]))  # 0
    # print(first_removal_for_mirror([3, 1, 2, 3]))         # 1
    # print(first_removal_for_mirror([4, 8, 9, 8, 4]))      # 2
    # print(first_removal_for_mirror([1, 2, 2, 2, 2, 1]))  # 1
    # print(first_removal_for_mirror([1, 2, 3, 4]))         # -1
    print(first_removal_for_mirror([6]))                  # 0
    # print(first_removal_for_mirror([]))                   # -1


if __name__ == "__main__":
    main()