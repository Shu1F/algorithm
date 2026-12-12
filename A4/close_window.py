def count_close_pairs(values, k):
    n = len(values)
    left = 0
    right = 1
    count = 0

    while left < n - 1:
        right = max(right, left + 1)

        if right < n and values[right] - values[left] <= k:
            right += 1
        else:
            count += right - (left + 1)
            left += 1
    return count

def main():
    print(count_close_pairs([1, 3, 4, 8, 10], 3))  # 4
    print(count_close_pairs([1, 2, 3, 4], 1))       # 3
    print(count_close_pairs([1, 5, 9], 3))          # 0
    print(count_close_pairs([5], 3))               # 0


if __name__ == "__main__":
    main()