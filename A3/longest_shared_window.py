def longest_shared_window(first, second):
    i = 0
    j = 0
    current_start = None
    current_end = None
    best = None

    while i < len(first) and j < len(second):

        start = max(first[i][0], second[j][0])
        end = min(first[i][1], second[j][1])

        if start < end:
            if current_start is None:
                current_start, current_end = start, end
            elif start == current_end:
                current_end = end
            else:
                if best is None or current_end - current_start > best[1] - best[0]:
                    best = (current_start, current_end)
                current_start, current_end = start, end

        if first[i][1] <= second[j][1]:
            i += 1
        else:
            j += 1

    if current_start is not None:
        if best is None or current_end - current_start > best[1] - best[0]:
            best = (current_start, current_end)

    return best
        

def main():
    print(longest_shared_window([], [(0, 4)]))                      # None
    print(longest_shared_window([(0, 2)], [(2, 4)]))                # None
    print(longest_shared_window([(-3, 6)], [(0, 4)]))               # (0, 4)
    print(longest_shared_window([(0, 4), (4, 8)], [(1, 5), (5, 7)]))  # (1, 7)
    print(longest_shared_window([(0, 10)], [(1, 3), (4, 9)]))       # (4, 9)
    print(longest_shared_window([(0, 10)], [(1, 5), (6, 10)]))      # (1, 5)


if __name__ == "__main__":
    main()