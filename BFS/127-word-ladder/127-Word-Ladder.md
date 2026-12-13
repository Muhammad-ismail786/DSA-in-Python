# LeetCode 127: Word Ladder

## Intuition

We need to find the shortest transformation sequence from `beginWord` to `endWord`.

We can use **Breadth-First Search (BFS)** because BFS explores all possible transformations level by level and guarantees the shortest path in an unweighted graph.

Each word represents a node, and two words are connected if they differ by exactly one character.

## Approach

1. Convert `wordList` into a `set` for fast lookup.
2. Check if `endWord` exists in the dictionary. If not, return `0`.
3. Initialize a queue with `beginWord` and step count `1`.
4. Use a `visited` set to avoid processing the same word multiple times.
5. For each word:
   - Change each character from `'a'` to `'z'`.
   - Generate a new word.
   - Check whether the new word exists in the dictionary and has not been visited.
   - If valid, add it to the queue with `steps + 1`.
6. If the current word equals `endWord`, return the number of steps.
7. If no transformation is possible, return `0`.

## Complexity

- Time complexity: \(O(N \times L^2 \times 26)\)

- Space complexity: \(O(N \times L)\)

Where:
- `N` = Number of words in `wordList`.
- `L` = Length of each word.
- `26` = Number of lowercase English letters.

Note: Python string slicing takes \(O(L)\) time when generating each new word.

## Code

### Python

```python
class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        from collections import deque

        words = set(wordList)

        if endWord not in words:
            return 0

        q = deque([(beginWord, 1)])
        visited = {beginWord}

        while q:
            word, steps = q.popleft()

            if word == endWord:
                return steps

            for i in range(len(word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    new_word = word[:i] + ch + word[i + 1:]

                    if new_word in words and new_word not in visited:
                        visited.add(new_word)
                        q.append((new_word, steps + 1))

        return 0
```

### Python3

```python
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        from collections import deque

        words = set(wordList)

        if endWord not in words:
            return 0

        q = deque([(beginWord, 1)])
        visited = {beginWord}

        while q:
            word, steps = q.popleft()

            if word == endWord:
                return steps

            for i in range(len(word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    new_word = word[:i] + ch + word[i + 1:]

                    if new_word in words and new_word not in visited:
                        visited.add(new_word)
                        q.append((new_word, steps + 1))

        return 0
```
