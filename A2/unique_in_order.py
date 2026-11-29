def unique_in_order(nums):
    seen = set()
    result_list = []
    for num in nums:
        if num not in seen:
            result_list.append(num)
            seen.add(num)
    return result_list

def main():
    print(unique_in_order([9, 4, 9, 2, 4]))  # [4, 9]

if __name__ == "__main__":
    main()