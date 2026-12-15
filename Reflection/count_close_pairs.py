def count_close_pairs(values, k):
    length = len(values)
    i = 0
    j = 1
    count = 0

    while i < length - 1:
        j = max(j, i + 1)
        if j < length and values[j] - values[i] <= k:
            j += 1
        else:
            count += j - (i + 1)
            i += 1

    return count

def main():
    print(count_close_pairs([1, 3, 4, 8, 10], 3))  # 期待値: 4
    print(count_close_pairs([1, 2, 3, 4], 1))       # 期待値: 3
    print(count_close_pairs([1, 5, 9], 3))          # 期待値: 0
    print(count_close_pairs([5], 3))               # 期待値: 0


if __name__ == "__main__":
    main()