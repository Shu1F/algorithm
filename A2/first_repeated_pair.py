def first_repeated_pair(pairs):
    seen = set()

    for idx, pair in enumerate(pairs):
        if pair in seen:
            return idx
        seen.add(pair)
    return -1

def main():
    print(first_repeated_pair([(4, 9), (9, 4), (4, 2), (4, 9)]))  # 3
    print(first_repeated_pair([(1, 2), (2, 1)]))                   # -1
    print(first_repeated_pair([(0, 0), (0, 0)]))                   # 1
    print(first_repeated_pair([]))                               # -1


if __name__ == "__main__":
    main()