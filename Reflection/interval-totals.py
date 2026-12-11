def interval_totals(values, queries):
    sum_list = []
    result_list = []
    num = 0
    num_idx = 0
    for value in values:
        sum_list.append(num + value)
        num = sum_list[num_idx]
        num_idx += 1
    
    for idx in range(len(queries)):
        if queries[idx][0] == 0: 
            result_list.append(sum_list[queries[idx][1]] - 0)
        else: 
            result_list.append(sum_list[queries[idx][1]] - (sum_list[queries[idx][0] - 1]))
    return result_list
    
def main():
    values = [4, -2, 0, 5, -3]
    queries = [(0, 0), (1, 3), (0, 4), (4, 4), (1, 3)]

    print(interval_totals(values, queries))  # [4, 3, 4, -3, 3]
    print(interval_totals([-7], [(0, 0)]))   # [-7]
    print(interval_totals(values, []))      # []


if __name__ == "__main__":
    main()