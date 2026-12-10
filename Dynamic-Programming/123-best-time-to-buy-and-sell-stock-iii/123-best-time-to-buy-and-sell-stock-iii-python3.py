
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy1 = prices[0]
        sell1 = 0
        buy2 = prices[0]
        sell2 = 0

        for price in prices:
            buy1 = min(buy1, price)

            sell1 = max(sell1, price - buy1)

            buy2 = min(buy2, price - sell1)

            sell2 = max(sell2, price - buy2)

        return sell2


if __name__ == "__main__":
    prices = [3, 3, 5, 0, 0, 3, 1, 4]

    solution = Solution()
    result = solution.maxProfit(prices)

    print("Maximum Profit:", result)
