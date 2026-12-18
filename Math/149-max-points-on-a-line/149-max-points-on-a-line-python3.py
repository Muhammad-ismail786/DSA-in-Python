
from math import gcd


class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)

        if n <= 2:
            return n

        ans = 0

        for i in range(n):
            slope_count = {}
            current_max = 0

            for j in range(i + 1, n):
                dx = points[j][0] - points[i][0]
                dy = points[j][1] - points[i][1]

                g = gcd(abs(dx), abs(dy))

                dx //= g
                dy //= g

                # Normalize slope
                if dx < 0:
                    dx = -dx
                    dy = -dy

                if dx == 0:
                    dy = 1

                if dy == 0:
                    dx = 1

                slope = (dy, dx)

                slope_count[slope] = slope_count.get(slope, 0) + 1

                current_max = max(current_max, slope_count[slope])

            ans = max(ans, current_max + 1)

        return ans


if __name__ == "__main__":
    solution = Solution()

    points1 = [[1, 1], [2, 2], [3, 3]]

    points2 = [
        [1, 1],
        [3, 2],
        [5, 3],
        [4, 1],
        [2, 3],
        [1, 4]
    ]

    print("Example 1 Output:", solution.maxPoints(points1))
    print("Example 2 Output:", solution.maxPoints(points2))
