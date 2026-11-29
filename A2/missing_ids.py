def missing_ids(ids, n):
    set_ids = set(ids)
    result_list = []
    for i in range(1, n+1):
        if i not in set_ids:
            result_list.append(i)
    return result_list


def main():
    print(missing_ids([2, 2, 5], 5))  # [1, 3, 4]
    print(missing_ids([6, 1, 2], 7))  # []
    print(missing_ids([], 3))         # [1, 2, 3]
    print(missing_ids([], 0))         # []


if __name__ == "__main__":
    main()