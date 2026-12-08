# 87. Scramble String

**Difficulty:** Hard

**Topics:** String, Recursion, Dynamic Programming, Memoization

**Languages:** Python, Python3

## Intuition

We need to check whether `s2` can be obtained by recursively splitting and swapping the substrings of `s1`.

We use **Recursion + Memoization (Dynamic Programming)** to solve this problem.

At every possible splitting position, we have two choices:

1. **Without Swapping:** Keep both substrings in their original order.
2. **With Swapping:** Swap the two substrings.

If either possibility produces a valid scramble string, return `True`.

We also use memoization to store previously calculated results and avoid repeated calculations.

## Approach

1. If both strings are equal, return `True`.
2. Sort both strings. If their characters are different, return `False`.
3. Create a memoization key using both strings.
4. If the result already exists in the memoization dictionary, return the stored result.
5. Try every possible splitting position from `1` to `n - 1`.
6. Check both possibilities:
   - Without swapping.
   - With swapping.
7. If either possibility returns `True`, store and return `True`.
8. If no splitting works, store and return `False`.

## Complexity

- **Time complexity:** Approximately \(O(n^4)\), considering substring creation and sorting overhead.
- **Space complexity:** \(O(n^3)\) for memoization and recursion-related storage.

## Code (Python)

```python
class Solution(object):

    def __init__(self):
        self.memo = {}

    def solve(self, s1, s2):

        if s1 == s2:
            return True

        if sorted(s1) != sorted(s2):
            return False

        key = (s1, s2)

        if key in self.memo:
            return self.memo[key]

        n = len(s1)

        for i in range(1, n):

            # Without swapping
            without_swap = (
                self.solve(s1[:i], s2[:i]) and
                self.solve(s1[i:], s2[i:])
            )

            if without_swap:
                self.memo[key] = True
                return True

            # With swapping
            with_swap = (
                self.solve(s1[:i], s2[n-i:]) and
                self.solve(s1[i:], s2[:n-i])
            )

            if with_swap:
                self.memo[key] = True
                return True

        self.memo[key] = False
        return False

    def isScramble(self, s1, s2):
        self.memo = {}
        return self.solve(s1, s2)


if __name__ == "__main__":

    sol = Solution()

    s1 = "great"
    s2 = "rgeat"

    print(sol.isScramble(s1, s2))
```

## Example 1

**Input:**
```text
s1 = "great"
s2 = "rgeat"
```

**Output:**
```text
True
```

## Example 2

**Input:**
```text
s1 = "abcde"
s2 = "caebd"
```

**Output:**
```text
False
```

## Example 3

**Input:**
```text
s1 = "a"
s2 = "a"
```

**Output:**
```text
True
```
