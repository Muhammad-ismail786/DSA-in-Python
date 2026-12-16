
# 140. Word Break II | Backtracking + Memoization | Top-Down Dynamic Programming | Python

## Intuition

We need to generate all possible sentences by splitting the given string into valid dictionary words.

At every position, we try different prefixes of the string.

If a prefix exists in the dictionary, we recursively solve the remaining substring.

We use memoization to save previously calculated results and avoid repeating the same work.

## Approach

1. Convert `wordDict` into a set for faster word lookup.
2. Create a recursive function `solve(start)` that generates valid sentences from the current index.
3. Build a word character by character.
4. Check whether the current word exists in the dictionary.
5. If it exists, recursively find all valid sentences from the remaining substring.
6. Combine the current word with every valid suffix.
7. Store the results in `memo[start]`.
8. Return `solve(0)` to generate all possible sentences.

## Complexity

- Time complexity: Output-sensitive and can be exponential in the length of the string because the number of valid sentences can be exponential.
- Space complexity: O(n) recursion and memoization states, excluding the memory required to store generated sentences. The output and memoized sentences can require exponential space.

## Code

### Python

```python
class Solution(object):
    def wordBreak(self, s, wordDict):
        word_set = set(wordDict)
        memo = {}

        def solve(start):
            if start == len(s):
                return [""]

            if start in memo:
                return memo[start]

            result = []
            word = ""

            for i in range(start, len(s)):
                word += s[i]

                if word in word_set:
                    suffixes = solve(i + 1)

                    for suffix in suffixes:
                        if suffix:
                            result.append(word + " " + suffix)
                        else:
                            result.append(word)

            memo[start] = result
            return result

        return solve(0)


if __name__ == "__main__":
    solution = Solution()

    s = "catsanddog"
    wordDict = ["cat", "cats", "and", "sand", "dog"]

    print(solution.wordBreak(s, wordDict))
```

### Python3

```python
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        memo = {}

        def solve(start: int) -> list[str]:
            if start == len(s):
                return [""]

            if start in memo:
                return memo[start]

            result = []
            word = ""

            for i in range(start, len(s)):
                word += s[i]

                if word in word_set:
                    suffixes = solve(i + 1)

                    for suffix in suffixes:
                        if suffix:
                            result.append(word + " " + suffix)
                        else:
                            result.append(word)

            memo[start] = result
            return result

        return solve(0)


if __name__ == "__main__":
    solution = Solution()

    s = "catsanddog"
    wordDict = ["cat", "cats", "and", "sand", "dog"]

    print(solution.wordBreak(s, wordDict))
```
