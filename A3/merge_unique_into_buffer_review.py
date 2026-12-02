def merge_unique_into_buffer(buf, m, other):
    m_idx = m - 1
    buf_idx = len(buf) - 1
    other_idx = len(other) - 1

    # while(buf_idx > 0):
    #     if other[other_idx] >= buf[m_idx]:
    #         buf[buf_idx] = other[other_idx]
    #         other_idx -= 1
    #     else:
    #         buf[buf_idx] = buf[m_idx]
    #         m_idx -= 1
    #     buf_idx -= 1

    while other_idx >= 0:
        if m_idx < 0 or other[other_idx] >= buf[m_idx]:
            buf[buf_idx] = other[other_idx]
            other_idx -= 1
        else:
            buf[buf_idx] = buf[m_idx]
            m_idx -= 1
        buf_idx -= 1

    k = 0
    for read_idx in range(len(buf)):
        if k == 0 or buf[read_idx] != buf[k - 1]:
            buf[k] = buf[read_idx]
            k += 1
    return k

def main():
    print(merge_unique_into_buffer([1, 3, 3, 8, None, None, None, None], 4, [1, 2, 3, 9]))
    # cases = [
    #     ([1, 3, 3, 8, None, None, None, None], 4, [1, 2, 3, 9], [1, 2, 3, 8, 9]),
    #     ([None, None, None], 0, [-2, -2, 4], [-2, 4]),
    #     ([2, 2, 4], 3, [], [2, 4]),
    #     ([7, 7, None, None], 2, [7, 7], [7]),
    #     ([], 0, [], []),
    # ]

    # for buf, m, other, expected in cases:
    #     original_length = len(buf)
    #     original_other = other.copy()

    #     k = merge_unique_into_buffer(buf, m, other)

    #     assert k == len(expected)
    #     assert buf[:k] == expected
    #     assert len(buf) == original_length
    #     assert other == original_other

    # print("すべてのテストに通りました")


if __name__ == "__main__":
    main()