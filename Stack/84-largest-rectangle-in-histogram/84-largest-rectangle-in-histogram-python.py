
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

    result = largestRectangleArea(heights)

    print("Largest Rectangle Area:", result)


if __name__ == "__main__":
    main()
