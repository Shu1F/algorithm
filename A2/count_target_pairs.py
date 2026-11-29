def count_target_pairs(a, b, target):
    targrt_count = 0
    for num_a in a:
        for num_b in b:
            if num_a + num_b == target:
                targrt_count += 1
    return targrt_count


def main():
    print(count_target_pairs([1, 1, 2], [2, 3, 3], 3))  # 5
    print(count_target_pairs([0, -1], [0, 1], 0))       # 2
    print(count_target_pairs([2], [2, 2], 5))           # 0
    print(count_target_pairs([], [3], 3))              # 0


if __name__ == "__main__":
    main()