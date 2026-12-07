# 85. Maximal Rectangle

**Difficulty:** Hard

**Topics:** Array, Dynamic Programming, Stack, Matrix, Monotonic Stack

## Intuition

My first thought is to find the largest rectangle containing only `1`s in the given binary matrix.

Instead of checking every possible rectangle, I can convert each row into a histogram.

For every column:
- If the current cell is `'1'`, increase its height by 1.
- If the current cell is `'0'`, reset its height to 0.

After updating the heights for each row, the problem becomes the **Largest Rectangle in Histogram** problem (LeetCode 84).

I can solve that histogram problem efficiently using a monotonic increasing stack.

By calculating the largest rectangle for every row and keeping track of the maximum area, I can find the maximal rectangle in the entire matrix.

## Approach

1. Check whether the matrix is empty. If it is, return `0`.

2. Create a `heights` array of size equal to the number of columns, initialized with zeros.

3. Traverse each row of the matrix:
   - If the current cell is `'1'`, increment the corresponding height.
   - If the current cell is `'0'`, reset the corresponding height to `0`.

4. After updating the heights, treat the array as a histogram.

5. Use a monotonic increasing stack to find the largest rectangle in that histogram:
   - Store histogram indexes in the stack.
   - When the current height is smaller than the height at the stack's top index, pop the index.
   - Calculate the rectangle's height and width.
   - Update the maximum area.

6. Repeat this process for every row and return the maximum rectangle area found.

## Complexity

- **Time complexity:** \(O(rows \times cols)\)

  Each matrix cell is processed once. For every row, each histogram index is pushed and popped from the stack at most once.

- **Space complexity:** \(O(cols)\)

  The heights array and monotonic stack require space proportional to the number of columns.

## Python Code

```python
class Solution(object):
    def largestRectangleArea(self, heights):
        stack = []
        max_area = 0
        n = len(heights)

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

            stack.append(i)

        return max_area

    def maximalRectangle(self, matrix):
        if not matrix:
            return 0

        rows = len(matrix)
        cols = len(matrix[0])

        heights = [0] * cols
        max_area = 0

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == '1':
                    heights[j] += 1
                else:
                    heights[j] = 0

            max_area = max(
                max_area,
                self.largestRectangleArea(heights)
            )

        return max_area
```

## Python3 Code

```python
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        max_area = 0
        n = len(heights)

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

            stack.append(i)

        return max_area

    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        if not matrix:
            return 0

        rows = len(matrix)
        cols = len(matrix[0])

        heights = [0] * cols
        max_area = 0

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == '1':
                    heights[j] += 1
                else:
                    heights[j] = 0

            max_area = max(
                max_area,
                self.largestRectangleArea(heights)
            )

        return max_area
```

## Example

**Input:**

```text
matrix = [
    ["1","0","1","0","0"],
    ["1","0","1","1","1"],
    ["1","1","1","1","1"],
    ["1","0","0","1","0"]
]
```

**Output:**

```text
6
```

**Explanation:**

The largest rectangle contains 2 rows and 3 columns.

Area = 2 × 3 = 6.

## Key Concepts

- Histogram
- Monotonic Increasing Stack
- Largest Rectangle in Histogram (LeetCode 84)
- Dynamic Height Calculation
