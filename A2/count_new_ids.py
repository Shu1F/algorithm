def count_new_ids(batches):
    result_list = []
    seen_ids = set()
    for batch in batches:
        batch_count = 0
        for num in batch:
            if num not in seen_ids:
                seen_ids.add(num)
                batch_count += 1
        result_list.append(batch_count)
    return result_list

def main():
    print(count_new_ids([[4, 9, 4], [9, 2], [], [2, 7, 7]]))
    # [2, 1, 0, 1]

    print(count_new_ids([[], [3, 3], [3], []]))
    # [0, 1, 0, 0]

    print(count_new_ids([]))
    # []


if __name__ == "__main__":
    main()