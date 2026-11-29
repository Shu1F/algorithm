# def has_consistent_codes(ids, codes):
#     assign_dict = {}
#     for idx, id in enumerate(ids):
#         if id not in assign_dict:
#             assign_dict[id] = codes[idx]
#         elif assign_dict[id] != codes[idx]:
#             return False
#     return True



def has_consistent_codes(ids, codes):
    assign_dict = {}
    for idx, id in enumerate(ids):
        if id not in assign_dict:
            assign_dict[id] = codes[idx]
        elif assign_dict[id] != codes[idx]:
            return False
    return True


def main():
    print(has_consistent_codes([4, 9, 4], [0, 8, 0]))  # True
    print(has_consistent_codes([4, 9, 4], [0, 8, 8]))  # False
    print(has_consistent_codes([4, 9], [7, 7]))        # True
    print(has_consistent_codes([], []))                # True


if __name__ == "__main__":
    main()