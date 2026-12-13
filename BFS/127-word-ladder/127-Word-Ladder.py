
from collections import deque


def ladderLength(beginWord, endWord, wordList):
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
            original = word[i]

            for ch in "abcdefghijklmnopqrstuvwxyz":
                new_word = word[:i] + ch + word[i + 1:]

                if new_word in words and new_word not in visited:
                    visited.add(new_word)
                    q.append((new_word, steps + 1))

    return 0


def main():
    beginWord = "hit"
    endWord = "cog"

    wordList = [
        "hot", "dot", "dog", "lot", "log", "cog"
    ]

    result = ladderLength(beginWord, endWord, wordList)

    print("Shortest Transformation Length:", result)


if __name__ == "__main__":
    main()
