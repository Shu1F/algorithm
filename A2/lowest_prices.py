def lowest_prices(offers):
    material_dict = {}
    for i, num in offers:
        if i not in material_dict or num < material_dict[i]:


def main():
    print(lowest_prices([(9, 80), (4, 120), (4, 100), (9, 95)]))
    # [(9, 80), (4, 100)]

    # print(lowest_prices([(3, 10), (3, 0), (3, 8)]))
    # # [(3, 0)]

    # print(lowest_prices([]))
    # # []


if __name__ == "__main__":
    main()