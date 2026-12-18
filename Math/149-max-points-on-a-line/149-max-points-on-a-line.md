
# 149. Max Points on a Line

## Intuition

We need to find the maximum number of points that lie on the same straight line.

We can use the slope between two points to determine whether they lie on the same line. If multiple points have the same slope from a fixed starting point, they belong to the same straight line.

We use GCD (Greatest Common Divisor) to simplify the slope and represent equivalent slopes in the same format.

## Approach

1. Iterate through each point and consider it as the starting point.
2. Calculate `dx` and `dy` between the starting point and every other point.
3. Use GCD to simplify the slope.
4. Normalize the slope to handle negative, horizontal, and vertical lines.
5. Store each normalized slope as a tuple in a dictionary.
6. Count how many points share the same slope.
7. Update the maximum number of points found on the same line.

Finally, return the maximum count.

## Complexity

- Time complexity: O(n² log C)

  We iterate through every pair of points and use GCD to normalize their slopes, where C represents the maximum coordinate difference.

- Space complexity: O(n)

  The dictionary stores at most n-1 different slopes for each starting point.

## Python Code

```python
from math import gcd


class Solution(object):
    def maxPoints(self, points):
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
        [1, 1], [3, 2], [5, 3],
        [4, 1], [2, 3], [1, 4]
    ]

    print("Example 1 Output:", solution.maxPoints(points1))
    print("Example 2 Output:", solution.maxPoints(points2))
```

## Python3 Code

```python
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
        [1, 1], [3, 2], [5, 3],
        [4, 1], [2, 3], [1, 4]
    ]

    print("Example 1 Output:", solution.maxPoints(points1))
    print("Example 2 Output:", solution.maxPoints(points2))
```
