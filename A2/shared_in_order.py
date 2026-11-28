from collections import Counter

def shared_in_order(a, b):
    countsA = Counter(a)
    countsB = Counter(b)
    resultList = []
    for _, numA in enumerate(countsA):
        if numA in countsB:
            resultList.append(numA)
    return resultList

def main():
    print(shared_in_order([4, 9, 4, 2, 9], [9, 4, 8]))  # [4, 9]
    # print(shared_in_order([3, 1, 3], [1, 3, 1]))        # [3, 1]
    # print(shared_in_order([1, 2], [3, 4]))              # []
    # print(shared_in_order([], [1]))                     # []


if __name__ == "__main__":
    main()