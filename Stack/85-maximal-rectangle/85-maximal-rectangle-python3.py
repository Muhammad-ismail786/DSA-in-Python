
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


def main():
    solution = Solution()

    # Test Case 1
    matrix1 = [
        ["1", "0", "1", "0", "0"],
        ["1", "0", "1", "1", "1"],
        ["1", "1", "1", "1", "1"],
        ["1", "0", "0", "1", "0"]
    ]

    print("Test Case 1:", solution.maximalRectangle(matrix1))

    # Test Case 2
    matrix2 = [
        ["0"]
    ]

    print("Test Case 2:", solution.maximalRectangle(matrix2))

    # Test Case 3
    matrix3 = [
        ["1"]
    ]

    print("Test Case 3:", solution.maximalRectangle(matrix3))


if __name__ == "__main__":
    main()
