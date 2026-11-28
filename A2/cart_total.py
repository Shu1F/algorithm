def cart_total(prices, order):
    price_by_id = {}
    sum = 0
    for item_id, unit_price in prices:
        price_by_id[item_id] = unit_price
    
    for i in range(len(order)):
        if order[i] in price_by_id:
            sum += price_by_id[order[i]]
        else:
            return -1
    return sum



def main():
    print(cart_total([(4, 120), (9, 80)], [9, 9, 4]))  # 280
    print(cart_total([(4, 120)], [4, 8]))               # -1
    print(cart_total([(4, 0)], [4]))                    # 0
    print(cart_total([], []))                           # 0


if __name__ == "__main__":
    main()