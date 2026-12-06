
def minWindow(s: str, t: str) -> str:
    if len(s) < len(t):
        return ""

    freq = [0] * 128

    for char in t:
        freq[ord(char)] += 1

    left = 0
    required = len(t)

    min_length = float('inf')
    start = 0

    for right in range(len(s)):

        if freq[ord(s[right])] > 0:
            required -= 1

        freq[ord(s[right])] -= 1

        while required == 0:
            window_length = right - left + 1

            if window_length < min_length:
                min_length = window_length
                start = left

            freq[ord(s[left])] += 1

            if freq[ord(s[left])] > 0:
                required += 1

            left += 1

    if min_length == float('inf'):
        return ""

    return s[start:start + min_length]


def main():
    s = "ADOBECODEBANC"
    t = "ABC"

    result = minWindow(s, t)

    print("String s:", s)
    print("String t:", t)
    print("Minimum Window:", result)


if __name__ == "__main__":
    main()
