def suffix_equal(text_a, index_a, text_b, index_b):
    while True:
        index_a = next_alnum(text_a, index_a)
        index_b = next_alnum(text_b, index_b)

        if index_a == len(text_a) or index_b == len(text_b):
            return index_a == len(text_a) and index_b == len(text_b)
        
        if text_a[index_a].lower() != text_b[index_b].lower():
            return False
        index_a += 1
        index_b += 1


def next_alnum(text, idx):
    # not で記号の時はスキップ
    while idx < len(text) and not text[idx].isalnum():
        idx += 1
    return idx

def same_label_with_one_edit(a, b):
    idx_a = 0
    idx_b = 0
    while True:
        idx_a = next_alnum(a, idx_a)
        idx_b = next_alnum(b, idx_b)

        # 文字列の終点まで行ったらループを抜ける
        if idx_a == len(a) or idx_b == len(b):
            break

        if a[idx_a].lower() != b[idx_b].lower():
            break

        idx_a += 1
        idx_b += 1

    if idx_a == len(a):
        return idx_b == len(b) or next_alnum(b, idx_b + 1) == len(b)
    
    if idx_b == len(b):
        return next_alnum(a, idx_a + 1) == len(a)
    
    return (
        suffix_equal(a, idx_a + 1, b, idx_b)
        or suffix_equal(a, idx_a, b, idx_b + 1)
        or suffix_equal(a, idx_a + 1, b, idx_b + 1)
    )

def main():
    cases = [
        ("Acme-19", "acme19", True),
        ("AB-12", "a bX12", True),
        ("aA--b", "ab", True),
        ("a-0b", "a-9b", True),
        ("---", "Q", True),
        ("---", "?!", True),
        ("ABCD", "abdc", False),
        ("abc", "abc-12", False),
    ]

    for a, b, expected in cases:
        actual = same_label_with_one_edit(a, b)
        assert actual is expected, (a, b, actual, expected)

    print("すべてのテストに通りました")


if __name__ == "__main__":
    main()