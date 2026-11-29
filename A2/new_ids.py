def new_ids(known, incoming):
    seen = set(known)
    result_list = []

    for num in incoming:
        if num not in seen:
            result_list.append(num)
            seen.add(num)
    return result_list


def main():
    print(new_ids([4, 9], [9, 2, 2, 4, 7, 2]))  # [2, 7]
    print(new_ids([], [3, 3, 1]))                # [3, 1]
    print(new_ids([1, 2], [2, 1]))                # []
    print(new_ids([1], []))                      # []


if __name__ == "__main__":
    main()