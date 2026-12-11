def interval_totals(values, queries):
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    
    result_list = []
    for left, right in queries:
        total = prefix[right + 1] - prefix[left]
        result_list.append(total)
    return result_list
    
def main():
    values = [4, -2, 0, 5, -3]
    queries = [(0, 0), (1, 3), (0, 4), (4, 4), (1, 3)]

    print(interval_totals(values, queries))  # [4, 3, 4, -3, 3]
    print(interval_totals([-7], [(0, 0)]))   # [-7]
    print(interval_totals(values, []))      # []


if __name__ == "__main__":
    main()