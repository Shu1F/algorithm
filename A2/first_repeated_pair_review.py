def first_repeated_pair(nums):
    seen = set()
    for idx in range(len(nums)):
        if nums[idx] not in seen:
            seen.add(nums[idx])
        else:
            return idx
    return -1

def main():
    print(first_repeated_pair([(4, 9), (9, 4), (4, 2), (4, 9)]))  # 3
    print(first_repeated_pair([(1, 2), (2, 1)]))                   # -1
    print(first_repeated_pair([(0, 0), (0, 0)]))                   # 1
    print(first_repeated_pair([]))                               # -1


if __name__ == "__main__":
    main()