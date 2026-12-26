
class Solution(object):
    def shortestPalindrome(self, s):
        rev = s[::-1]
        combined = s + "#" + rev

        lps = [0] * len(combined)

        length = 0
        i = 1

        while i < len(combined):
            if combined[i] == combined[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1

        longestPalindrome = lps[-1]

        remaining = s[longestPalindrome:]
        remaining = remaining[::-1]

        return remaining + s


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ("aacecaaa", "aaacecaaa"),
        ("abcd", "dcbabcd"),
        ("a", "a"),
        ("", ""),
        ("abb", "bbabb")
    ]

    for i, (input_str, expected) in enumerate(test_cases, 1):
        result = solution.shortestPalindrome(input_str)

        print("Test Case {}: {}".format(
            i, "PASSED" if result == expected else "FAILED"
        ))
        print("Input: {}".format(input_str))
        print("Output: {}".format(result))
        print("Expected: {}".format(expected))
        print("------------------------")
