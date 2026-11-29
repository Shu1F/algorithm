def distances_to_previous(nums):
    result_list = []
    seen = {}

    for idx, far in enumerate(nums):
        if far not in seen:
            result_list.append(-1)
        else:
            result_list.append(idx - seen[far])
        seen[far] = idx
    return result_list

def main():
    print(distances_to_previous([4, 9, 4, 4, 9]))  # [-1, -1, 2, 1, 3]
    print(distances_to_previous([0, 0, 0]))        # [-1, 1, 1]
    print(distances_to_previous([]))               # []


if __name__ == "__main__":
    main()