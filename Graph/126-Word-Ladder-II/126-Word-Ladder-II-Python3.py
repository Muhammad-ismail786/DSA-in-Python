
from collections import defaultdict, deque
from typing import List


class Solution:
    def __init__(self):
        self.parents = defaultdict(list)
        self.ans = []

    def dfs(
        self,
        word: str,
        beginWord: str,
        path: List[str]
    ) -> None:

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

                            # Save all possible parents
                            self.parents[nextWord].append(current)

                            # Add each word only once per level
                            if nextWord not in levelVisited:
                                levelVisited.add(nextWord)

                                if nextWord == endWord:
                                    found = True
                                else:
                                    q.append(nextWord)

            visited.update(levelVisited)

        if found:
            path = [endWord]
            self.dfs(endWord, beginWord, path)

        return self.ans


if __name__ == "__main__":
    solution = Solution()

    beginWord = "hit"
    endWord = "cog"

    wordList = [
        "hot",
        "dot",
        "dog",
        "lot",
        "log",
        "cog"
    ]

    result = solution.findLadders(
        beginWord,
        endWord,
        wordList
    )

    for path in result:
        print(" -> ".join(path))
