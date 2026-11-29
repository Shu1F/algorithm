from collections import Counter


def same_inventory(a, b):
    countsA = Counter(a)
    countsB = Counter(b)
    return countsA == countsB


def main():
    print(same_inventory([4, 9, 4], [9, 4, 4]))  # True
    print(same_inventory([4, 9, 4], [9, 9, 4]))  # False
    print(same_inventory([4, 9], [4, 9, 9]))     # False
    print(same_inventory([], []))               # True


if __name__ == "__main__":
    main()