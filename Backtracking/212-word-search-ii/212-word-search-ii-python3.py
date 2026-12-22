
class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.word: str | None = None


class Solution:

    def dfs(
        self,
        board: list[list[str]],
        row: int,
        col: int,
        node: TrieNode,
        result: list[str]
    ) -> None:

        char = board[row][col]

        if char == '#':
            return

        if char not in node.children:
            return

        child = node.children[char]

        board[row][col] = '#'

        if child.word is not None:
            result.append(child.word)
            child.word = None

        rows = len(board)
        cols = len(board[0])

        if row > 0:
            self.dfs(board, row - 1, col, child, result)

        if row + 1 < rows:
            self.dfs(board, row + 1, col, child, result)

        if col > 0:
            self.dfs(board, row, col - 1, child, result)

        if col + 1 < cols:
            self.dfs(board, row, col + 1, child, result)

        board[row][col] = char

    def findWords(
        self,
        board: list[list[str]],
        words: list[str]
    ) -> list[str]:

        root = TrieNode()

        # Build Trie
        for word in words:
            node = root

            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()

                node = node.children[char]

            node.word = word

        result = []

        rows = len(board)
        cols = len(board[0])

        for row in range(rows):
            for col in range(cols):
                self.dfs(board, row, col, root, result)

        return result


def main():

    board = [
        ['o', 'a', 'a', 'n'],
        ['e', 't', 'a', 'e'],
        ['i', 'h', 'k', 'r'],
        ['i', 'f', 'l', 'v']
    ]

    words = ["oath", "pea", "eat", "rain"]

    solution = Solution()

    result = solution.findWords(board, words)

    print("Found words:", result)


if __name__ == "__main__":
    main()
