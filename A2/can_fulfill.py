from collections import Counter

def can_fulfill(stock, order):
    remaining = Counter(stock)
    for item in order:
        if remaining[item] == 0:
            return False
        remaining[item] -= 1
    return True


def main():
    print(can_fulfill([4, 9, 9], [9, 9, 4]))  # True
    print(can_fulfill([4, 9], [9, 9]))         # False
    print(can_fulfill([4, 9], [5]))            # False
    print(can_fulfill([], []))                 # True


if __name__ == "__main__":
    main()