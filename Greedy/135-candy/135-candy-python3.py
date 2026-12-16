
class Solution:
    def candy(self, ratings: list[int]) -> int:
        n = len(ratings)

        candies = [1] * n

        # First pass: Left to Right
        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        # Second pass: Right to Left
        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        # Calculate total candies
        total = 0

        for candy in candies:
            total += candy

        return total


def main():
    solution = Solution()

    ratings1 = [1, 0, 2]
    ratings2 = [1, 2, 2]

    print("Example 1:", solution.candy(ratings1))
    print("Example 2:", solution.candy(ratings2))


if __name__ == "__main__":
    main()
