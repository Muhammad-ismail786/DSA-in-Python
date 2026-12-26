
# 214. Shortest Palindrome | KMP Algorithm | Python

## Intuition

The goal is to convert the given string into the shortest possible palindrome by adding characters only at the beginning.

We can use the KMP (Knuth-Morris-Pratt) algorithm to efficiently find the longest palindromic prefix.

By combining the original string, a separator (`#`), and its reversed version, we can calculate the LPS (Longest Prefix Suffix) array.

The last value of the LPS array gives us the length of the longest palindromic prefix.

We reverse the remaining characters and prepend them to the original string to obtain the shortest palindrome.

## Approach

1. Reverse the original string.
2. Construct a combined string using `s + "#" + reverse(s)`.
3. Initialize an LPS array with zeros.
4. Calculate the LPS array using the KMP algorithm.
5. Get the longest palindromic prefix length from the last element of the LPS array.
6. Extract the remaining characters from the original string.
7. Reverse the remaining characters.
8. Prepend them to the original string and return the result.

## Complexity

- **Time complexity:** O(n) — Reversing the string, constructing the combined string, calculating the LPS array, and building the result take linear time.

- **Space complexity:** O(n) — The combined string and LPS array require linear extra space.

## Code

### Python

```python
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

        remaining = s[longestPalindrome:][::-1]

        return remaining + s
```

### Python3

```python
class Solution:
    def shortestPalindrome(self, s: str) -> str:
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

        remaining = s[longestPalindrome:][::-1]

        return remaining + s
```
