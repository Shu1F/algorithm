def check_alphabets(text, idx):
    while idx < len(text) and not text[idx].isalnum():
        idx += 1
    return idx

def same_rest(a, idx_a, b, idx_b):
    while True:
        idx_a = check_alphabets(a, idx_a)
        idx_b = check_alphabets(b, idx_b)

        if idx_a == len(a) or idx_b == len(b):
            return idx_a == len(a) and idx_b == len(b)
        
        if a[idx_a].lower() != b[idx_b].lower():
            return False
        
        idx_a += 1
        idx_b += 1

def same_label_with_one_edit(a, b):
    idx_a = 0
    idx_b = 0
    len_a = len(a) - 1
    len_b = len(b) - 1
    while True:
        idx_a = check_alphabets(a, idx_a)
        idx_b = check_alphabets(b, idx_b)

        if idx_a == len_a or idx_b == len_b:
            break

        if a[idx_a].lower() != b[idx_b].lower():
            break

        idx_a += 1
        idx_b += 1
    
    if idx_a == len_a:
        return idx_b == len_b or check_alphabets(b, idx_b + 1) == len_b
    if idx_b == len_b:
        return check_alphabets(a, idx_a + 1) == len_a
    
    return (
        same_rest(a, idx_a + 1, b, idx_b)
        or same_rest(a, idx_a, b, idx_b + 1)
        or same_rest(a, idx_a + 1, b, idx_b + 1)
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

    print("OK")


if __name__ == "__main__":
    main()