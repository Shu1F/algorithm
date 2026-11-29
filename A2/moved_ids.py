def moved_ids(before, after):
    result_list = []
    before_positions = {}
    for idx, before_num in enumerate(before):
        before_positions[before_num] = idx
    
    for idx, after_num in enumerate(after):
        if after_num in before_positions and before_positions[after_num] != idx:
            result_list.append(after_num)
    return result_list

def main():
    print(moved_ids([4, 9, 2], [9, 7, 2, 4]))  # [9, 4]
    # print(moved_ids([4, 9, 2], [9, 2]))        # [9, 2]
    # print(moved_ids([4, 9], [4, 9]))           # []
    # print(moved_ids([], [4]))                 # []


if __name__ == "__main__":
    main()