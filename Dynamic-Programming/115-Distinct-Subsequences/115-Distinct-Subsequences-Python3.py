
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m = len(s)
        n = len(t)

        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Empty string can be formed in exactly one way
        for i in range(m + 1):
            dp[i][0] = 1

        for i in range(1, m + 1):
            for j in range(1, n + 1):

                # Skip current character of s
                dp[i][j] = dp[i - 1][j]

                # If characters match, include it too
                if s[i - 1] == t[j - 1]:
                    dp[i][j] += dp[i - 1][j - 1]

        return dp[m][n]


if __name__ == "__main__":
    s = "rabbbit"
    t = "rabbit"

    solution = Solution()
    print(solution.numDistinct(s, t))
