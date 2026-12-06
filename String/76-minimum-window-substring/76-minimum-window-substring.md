# 76. Minimum Window Substring

## Intuition

We need to find the smallest substring in `s` that contains all characters of `t`, including duplicate characters.

We can use the **Sliding Window** technique with two pointers (`left` and `right`) to find the minimum window efficiently.

## Approach

1. Create a frequency array of size `128` to store the frequency of characters in `t`.
2. Use two pointers: `left` and `right` to maintain the current window.
3. Expand the window by moving `right` and decrease the frequency of the current character.
4. Whenever a required character is found, decrease `required`.
5. When `required == 0`, all characters of `t` are present in the current window.
6. Try to shrink the window by moving `left` to find a smaller valid substring.
7. Update the minimum window whenever a smaller valid substring is found.
8. Return the minimum substring. If no valid window exists, return an empty string.

## Complexity

- **Time Complexity:** \(O(m+n)\)
  - `m` is the length of `s`.
  - `n` is the length of `t`.
  - Each pointer moves through the string at most once.

- **Space Complexity:** \(O(1)\)
  - We use a fixed-size frequency array of 128 characters.

---

## Python — LeetCode

```python
class Solution(object):
    def minWindow(self, s, t):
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
```

## Python3 — LeetCode

```python
class Solution:
    def minWindow(self, s: str, t: str) -> str:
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
```

## Example

**Input:**
```text
s = "ADOBECODEBANC"
t = "ABC"
```

**Output:**
```text
"BANC"
```

**Explanation:**

The smallest substring containing all characters `A`, `B`, and `C` is `"BANC"`.

---

**Technique:** Sliding Window + Two Pointers + Frequency Array
