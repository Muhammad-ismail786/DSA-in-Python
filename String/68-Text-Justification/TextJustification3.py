
class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        result = []
        n = len(words)
        i = 0

        while i < n:
            j = i
            totalChars = 0

            # Pack as many words as possible
            while j < n and totalChars + len(words[j]) + (j - i) <= maxWidth:
                totalChars += len(words[j])
                j += 1

            wordCount = j - i
            spaces = maxWidth - totalChars
            line = ""

            # Last line or single word
            if j == n or wordCount == 1:
                for k in range(i, j):
                    line += words[k]

                    if k < j - 1:
                        line += " "

                line += " " * (maxWidth - len(line))

            else:
                gaps = wordCount - 1
                spacesPerGap = spaces // gaps
                extraSpaces = spaces % gaps

                for k in range(i, j - 1):
                    line += words[k]

                    currentSpaces = spacesPerGap

                    if k - i < extraSpaces:
                        currentSpaces += 1

                    line += " " * currentSpaces

                line += words[j - 1]

            result.append(line)
            i = j

        return result


if __name__ == "__main__":
    solution = Solution()

    words = [
        "This", "is", "an", "example",
        "of", "text", "justification."
    ]

    maxWidth = 16

    result = solution.fullJustify(words, maxWidth)

    for line in result:
        print("|" + line + "|")
