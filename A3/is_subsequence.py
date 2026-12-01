def is_subsequence(pattern, text):
    pattern_idx = 0
    text_idx = 0

    while(pattern_idx < len(pattern) and text_idx < len(text)):
        if pattern[pattern_idx] == text[text_idx]:
            pattern_idx += 1
            text_idx += 1
        else:
            text_idx += 1
    return len(pattern) == pattern_idx



def main():
    print(is_subsequence("ace", "abcde"))  # True
    print(is_subsequence("aec", "abcde"))  # False
    print(is_subsequence("aab", "ab"))     # False
    print(is_subsequence("", "abc"))      # True

if __name__ == "__main__":
    main()