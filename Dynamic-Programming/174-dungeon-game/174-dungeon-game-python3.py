
class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        m = len(dungeon)
        n = len(dungeon[0])

        dp = [[10**9] * (n + 1) for _ in range(m + 1)]

        dp[m][n - 1] = 1
        dp[m - 1][n] = 1

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):

                nextHealth = min(dp[i + 1][j], dp[i][j + 1])

                dp[i][j] = max(1, nextHealth - dungeon[i][j])

        return dp[0][0]


if __name__ == "__main__":

    dungeon = [
        [-2, -3, 3],
        [-5, -10, 1],
        [10, 30, -5]
    ]

    solution = Solution()

    result = solution.calculateMinimumHP(dungeon)

    print("Minimum Initial Health:", result)
