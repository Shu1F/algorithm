def count_pairs_in_sum_range(a, b, low, high):
    left = len(a)
    right = len(b)
    count = 0

    for x in a:
        while left > 0 and x + b[left - 1] >= low:
            left -= 1

        while right > 0 and x + b[right - 1] > high:
            right -= 1

        count += right - left

    return count
def main():
    cases = [
        ([1, 2, 4], [0, 2, 3], 3, 5, 5),
        ([-3, -1, 2], [-2, 0, 4], -3, 1, 5),
        ([1, 1], [2, 2, 2], 3, 3, 6),
        ([0, 0, 1], [-1, 0, 0, 2], 0, 0, 5),
        ([10, 20], [1, 2], 0, 5, 0),
        ([], [-2, 0], -5, 5, 0),
    ]

    for a, b, low, high, expected in cases:
        actual = count_pairs_in_sum_range(a, b, low, high)
        assert actual == expected, (a, b, low, high, actual, expected)

    print("すべてのテストに通りました")


if __name__ == "__main__":
    main()