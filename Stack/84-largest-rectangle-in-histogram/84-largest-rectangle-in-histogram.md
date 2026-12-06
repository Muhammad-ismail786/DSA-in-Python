# 84. Largest Rectangle in Histogram

**Difficulty:** Hard

**Topic:** Stack, Monotonic Stack

**Languages:** Python, Python3

## Intuition

We are given an array of histogram bar heights, where each bar has a width of 1.

Our goal is to find the largest rectangular area that can be formed using consecutive bars.

The area of a rectangle is:

`Area = Height * Width`

We can solve this problem efficiently using a Monotonic Increasing Stack.

The stack stores the indexes of bars in increasing order of height. Whenever we encounter a smaller height, we pop taller bars from the stack and calculate the maximum possible rectangle area for each popped bar.

## Approach

1. Create a stack to store the indexes of histogram bars.
2. Iterate through the heights array.
3. If the current height is smaller than the height at the stack's top:
   - Pop the top index.
   - Use its height as the rectangle's height.
   - Calculate the rectangle's width using the current index and the new stack top.
   - Calculate the area and update the maximum area.
4. If the stack becomes empty, the width is the current index.
5. Otherwise, the width is `current index - stack top - 1`.
6. After processing all bars, use an extra height of `0` to remove all remaining indexes from the stack.
7. Return the maximum rectangle area.

## Complexity

- **Time complexity:** O(n)

  Each index is pushed and popped from the stack at most once.

- **Space complexity:** O(n)

  The stack can store up to n indexes.

## Python Code

```python
def largestRectangleArea(heights):
    stack = []
    n = len(heights)
    max_area = 0

    for i in range(n + 1):
        current_height = 0 if i == n else heights[i]

        while stack and heights[stack[-1]] > current_height:
            height = heights[stack.pop()]

            if not stack:
                width = i
            else:
                width = i - stack[-1] - 1

            area = height * width
            max_area = max(max_area, area)

        if i < n:
            stack.append(i)

    return max_area


def main():
    heights = [2, 1, 5, 6, 2, 3]
    print("Largest Rectangle Area:", largestRectangleArea(heights))


if __name__ == "__main__":
    main()
```

## Python3 Code

```python
from typing import List

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        n = len(heights)
        max_area = 0

        for i in range(n + 1):
            current_height = 0 if i == n else heights[i]

            while stack and heights[stack[-1]] > current_height:
                height = heights[stack.pop()]

                if not stack:
                    width = i
                else:
                    width = i - stack[-1] - 1

                area = height * width
                max_area = max(max_area, area)

            if i < n:
                stack.append(i)

        return max_area


def main():
    heights = [2, 1, 5, 6, 2, 3]

    solution = Solution()
    print("Largest Rectangle Area:", solution.largestRectangleArea(heights))


if __name__ == "__main__":
    main()
```

