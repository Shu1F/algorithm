def edit_text(text, idx):
    skip_chr = 0

    while idx >= 0:
        char = text[idx]

        if char == "#":
            skip_chr += 1
        elif char == "@":
            skip_chr += 2
        elif skip_chr > 0:
            skip_chr -= 1
        else:
            return idx

        idx -= 1

    return -1


def same_edited_text(a, b):
    idx_a = len(a) - 1
    idx_b = len(b) - 1

    while True:
        idx_a = edit_text(a, idx_a)
        idx_b = edit_text(b, idx_b)

        if idx_a == -1 or idx_b == -1:
            return idx_a == idx_b

        if a[idx_a] != b[idx_b]:
            return False

        idx_a -= 1
        idx_b -= 1