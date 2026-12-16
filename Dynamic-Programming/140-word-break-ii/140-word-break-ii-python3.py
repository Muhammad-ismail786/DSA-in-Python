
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

    result = solution.wordBreak(s, wordDict)

    print("Possible sentences:")

    for sentence in result:
        print(sentence)
