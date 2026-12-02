def lowest_prices(offers):
    products_dict = {}
    result_list = []
    for id, price in offers:
        if id not in products_dict:
            products_dict[id] = price
        elif price <= products_dict[id]:
            products_dict[id] = price
    # return products_dict
    
    for result_id, result_price in products_dict.items():
        result_list.append((result_id, result_price))
    
    return result_list
    
def main():
    print(lowest_prices([(9, 80), (4, 120), (4, 100), (9, 95)]))
    # # [(9, 80), (4, 100)]

    # print(lowest_prices([(3, 10), (3, 0), (3, 8)]))
    # # [(3, 0)]

    # print(lowest_prices([]))
    # # []


if __name__ == "__main__":
    main()