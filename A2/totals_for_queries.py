def totals_for_queries(records, queries):
    id_quantity = 0
    result_list = []
    for query in queries:
        id_quantity = 0
        for record in records:
            if record[0] == query:
                id_quantity += record[1]
        result_list.append(id_quantity)
    return result_list
            

def main():
    print(totals_for_queries([(4, 2), (9, 3), (4, 5)], [4, 9, 7, 4]))
    # [7, 3, 0, 7]

    print(totals_for_queries([], [4, 9]))
    # [0, 0]

    print(totals_for_queries([(4, 2)], []))
    # []


if __name__ == "__main__":
    main()