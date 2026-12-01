def reverse_without_gaps(chars):
    if not chars: return None
    left = 0
    right = len(chars) - 1

    while right > left :
        if chars[left] != "#" and chars[right] != "#":
            tmp = chars[left]
            chars[left] = chars[right]
            chars[right] = tmp
            left += 1
            right -= 1
        elif chars[left] == "#" and chars[right] == "#":
            left += 1
            right -= 1
        elif chars[left] == "#" and chars[right] != "#":
            left += 1
        elif chars[right] == "#" and chars[left] != "#":
            right -= 1
    return None



def main():
    cases = [
        ("a#bc#d", "d#cb#a"),
        ("#a##bc#", "#c##ba#"),
        ("##", "##"),
        ("#a#", "#a#"),
        ("", ""),
    ]

    for original, expected in cases:
        chars = list(original)
        result = reverse_without_gaps(chars)

        assert result is None, f"入力 {original!r} で戻り値が {result!r}"
        assert chars == list(expected), (
            f"入力 {original!r} で結果が {''.join(chars)!r}、期待値は {expected!r}"
        )

    print("すべてのテストに通りました")


if __name__ == "__main__":
    main()