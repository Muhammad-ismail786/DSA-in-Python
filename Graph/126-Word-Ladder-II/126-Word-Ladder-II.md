
# Intuition

We need to find all shortest transformation sequences from `beginWord` to `endWord`.

Each transformation can change only one character, and the resulting word must exist in `wordList`.

We use BFS to find the shortest paths because BFS explores words level by level.

To find all shortest paths, we store all possible parents of each word using a dictionary.

After BFS, we use DFS with backtracking to generate all shortest transformation sequences.

# Approach

1. Convert `wordList` into a set for fast word lookup.

2. Check whether `endWord` exists in the dictionary. If not, return an empty list.

3. Start BFS using a queue, beginning with `beginWord`.

4. Generate neighboring words by changing one character at a time from `'a'` to `'z'`.

5. If a generated word exists in the dictionary and has not been visited in a previous level:
   - Store the current word as its parent.
   - Add the generated word to the current level's visited set.
   - Add it to the queue only once per level.

6. Update the visited set after processing the entire current level. This preserves all possible parents from the same level.

7. Stop BFS after completely processing the level in which `endWord` is found.

8. Use DFS to move backward from `endWord` to `beginWord` through the stored parents.

9. Use backtracking to explore every possible shortest path.

10. Reverse each path and add it to the final answer.

# Complexity

- Time complexity:
  - BFS: `O(N * 26 * L^2)`
  - DFS: `O(P * D * L)`
  - Total: `O(N * 26 * L^2 + P * D * L)`

- Space complexity:
  - Auxiliary space: `O(N * L + E * L + D)`
  - Output space: `O(P * D * L)`

Where:
- `N` = Number of words in the dictionary.
- `L` = Length of each word.
- `E` = Number of parent relationships.
- `P` = Number of shortest transformation sequences.
- `D` = Length of a shortest transformation sequence.

# Code

```python
from collections import defaultdict, deque
from typing import List


class Solution:
    def __init__(self):
        self.parents = defaultdict(list)
        self.ans = []

    def dfs(self, word, beginWord, path):
        if word == beginWord:
            self.ans.append(path[::-1])
            return

        for parent in self.parents[word]:
            path.append(parent)
            self.dfs(parent, beginWord, path)
            path.pop()

    def findLadders(
        self,
        beginWord: str,
        endWord: str,
        wordList: List[str]
    ) -> List[List[str]]:

        self.parents = defaultdict(list)
        self.ans = []

        wordSet = set(wordList)

        if endWord not in wordSet:
            return []

        q = deque([beginWord])
        visited = {beginWord}
        found = False

        while q and not found:
            levelSize = len(q)
            levelVisited = set()

            for _ in range(levelSize):
                current = q.popleft()

                for i in range(len(current)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        if c == current[i]:
                            continue

                        nextWord = (
                            current[:i] + c + current[i + 1:]
                        )

                        if (
                            nextWord in wordSet
                            and nextWord not in visited
                        ):
                            self.parents[nextWord].append(current)

                            if nextWord not in levelVisited:
                                levelVisited.add(nextWord)

                                if nextWord == endWord:
                                    found = True
                                else:
                                    q.append(nextWord)

            visited.update(levelVisited)

        if found:
            self.dfs(endWord, beginWord, [endWord])

        return self.ans


if __name__ == "__main__":
    solution = Solution()

    beginWord = "hit"
    endWord = "cog"

    wordList = [
        "hot", "dot", "dog", "lot", "log", "cog"
    ]

    print(solution.findLadders(beginWord, endWord, wordList))
```
