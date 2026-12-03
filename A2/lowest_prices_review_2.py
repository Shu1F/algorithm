def lowest_prices(offers):
    prices_dict = {}
    result_list = []

    for id, price in offers:
        if id not in prices_dict:
            prices_dict[id] = price
        elif prices_dict[id] > price:
            prices_dict[id] = price

    for id, price in prices_dict.items():
        result_list.append((id, price))
        
    return result_list


def main():
    print(lowest_prices([(9, 80), (4, 120), (4, 100), (9, 95)]))
    # [(9, 80), (4, 100)]

    print(lowest_prices([(3, 10), (3, 0), (3, 8)]))
    # [(3, 0)]

    print(lowest_prices([]))
    # []


if __name__ == "__main__":
    main()