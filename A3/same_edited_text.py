def same_edited_text(a, b):
    a_idx = len(a) - 1
    b_idx = len(b) - 1

    while True:
        a_idx = previous_kept_index(a, a_idx)
        b_idx = previous_kept_index(b, b_idx)

        if a_idx == -1 or b_idx == -1:
            return a_idx == b_idx
        
        if a[a_idx] != b[b_idx]:
            return False
        
        a_idx -= 1
        b_idx -= 1

def previous_kept_index(text, idx):
    skip = 0

    while idx > 0:
        char = text[idx]

        if char == "#":
            skip += 1
        elif char == "@":
            skip += 2
        elif skip > 0:
            skip -= 1
        else:
            return idx
        idx -= 1
    return -1




        
            

    

def main():
    cases = [
        ("ab#c", "ac", True),
        ("abcd@e", "abe", True),
        ("ab#@c", "@c", True),
        ("ab#d", "ac", False),
        ("abc@d", "a", False),
        ("", "a@@#@", True),
    ]

    for a, b, expected in cases:
        actual = same_edited_text(a, b)
        assert actual is expected, (
            f"入力 {a!r}, {b!r} で {actual!r}、期待値は {expected!r}"
        )

    print("すべてのテストに通りました")


if __name__ == "__main__":
    main()