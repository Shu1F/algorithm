def first_repeat(lst):
    seen = {}
    for idx, num in enumerate(lst):
        if num not in seen:
            seen[num] = idx
        else:
            firstIdx = seen.get(num)
            reIdx = idx
            return (firstIdx, reIdx)
    return (-1, -1)


def main():
    print(first_repeat([4, 9, 9, 4]))  # (1, 2)
    print(first_repeat([3, 1, 3, 3]))  # (0, 2)
    print(first_repeat([1, 2, 3]))     # (-1, -1)
    print(first_repeat([]))            # (-1, -1)


if __name__ == "__main__":
    main()