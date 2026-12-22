
class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:

        n = len(prices)

        # Unlimited transactions optimization
        if k >= n // 2:
            profit = 0

            for i in range(1, n):
                if prices[i] > prices[i - 1]:
                    profit += prices[i] - prices[i - 1]

            return profit

        # Initialize DP arrays
        buy: list[float] = [float('-inf')] * (k + 1)
        sell: list[int] = [0] * (k + 1)

        for price in prices:
            for t in range(1, k + 1):

                buy[t] = max(
                    buy[t],
                    sell[t - 1] - price
                )

                sell[t] = max(
                    sell[t],
                    int(buy[t] + price)
                )

        return sell[k]


def main() -> None:
    solution = Solution()

    k = 2
    prices = [3, 2, 6, 5, 0, 3]

    result = solution.maxProfit(k, prices)

    print("Maximum Profit:", result)


if __name__ == "__main__":
    main()
