def max_adjustment_pairs(values, low, high):
    if not values: return 0
    count = 0
    left = 0
    right = len(values) - 1

    while(right > left):
        if high >= values[left] + values[right] and values[left] + values[right] >= low:
            count += 1
            left += 1
            right -= 1
        elif high <= values[left] + values[right]:
            right -= 1
        elif values[left] + values[right] <= low:
            left += 1
    return count


def main():
    print(max_adjustment_pairs([], 0, 4))                          # 0
    print(max_adjustment_pairs([3], 6, 6))                         # 0
    print(max_adjustment_pairs([1, 2, 3, 6], 4, 7))                 # 2
    print(max_adjustment_pairs([1, 2, 5, 6, 9, 14], 10, 11))         # 2
    print(max_adjustment_pairs([-8, -5, -2, 1, 4, 7], 0, 2))        # 2
    print(max_adjustment_pairs([-3, -3, 0, 0, 3, 3], 0, 0))         # 3
    print(max_adjustment_pairs([2, 2, 2], 4, 4))                   # 1
    print(max_adjustment_pairs([1, 1, 2], 5, 6))                   # 0


if __name__ == "__main__":
    main()