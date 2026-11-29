def last_indices(nums, queries):
    nums_dict = {}
    for idx, num in enumerate(nums):
        nums_dict[num] = idx
    result_list = []
    for query in queries:
        result_list.append(nums_dict.get(query, -1))
    return result_list

def main():
    print(last_indices([4, 9, 4, 2], [4, 9, 7, 4]))  # [2, 1, -1, 2]
    # print(last_indices([5, 2, 2], [5, 2, 8]))         # [0, 2, -1]
    # print(last_indices([], [4]))                    # [-1]
    # print(last_indices([4], []))                    # []


if __name__ == "__main__":
    main()