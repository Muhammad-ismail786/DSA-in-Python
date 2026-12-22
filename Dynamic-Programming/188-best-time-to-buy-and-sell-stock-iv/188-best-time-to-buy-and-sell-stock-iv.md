
# 188. Best Time to Buy and Sell Stock IV | Optimized Dynamic Programming

## Intuition

The goal is to maximize stock trading profit while completing at most `k` transactions.

A transaction consists of buying and then selling one stock. We cannot buy another stock before selling the current one.

We use Dynamic Programming with two states:

- `buy[t]`: Maximum profit after buying a stock for transaction `t`.
- `sell[t]`: Maximum profit after completing at most `t` transactions.

For every stock price, we have two choices:

1. Buy the stock if it improves our previous buying state.
2. Sell the stock if it increases our previous selling state.

If `k >= n // 2`, unlimited transactions are possible, so we can collect every positive price difference between consecutive days.

## Approach

1. Calculate the number of days using `len(prices)`.

2. Check whether `k >= n // 2`.
   - If true, perform unlimited transactions.
   - Add every positive difference between consecutive prices.
   - Return the accumulated profit.

3. Otherwise, initialize two DP arrays:
   - `buy` with negative infinity to represent impossible buying states.
   - `sell` with `0` because no transaction initially means zero profit.

4. Iterate through every stock price.

5. For each price, iterate through transactions from `1` to `k`.

6. Update the buying state:

   `buy[t] = max(buy[t], sell[t - 1] - price)`

7. Update the selling state:

   `sell[t] = max(sell[t], buy[t] + price)`

8. Return `sell[k]` as the maximum achievable profit.

## Complexity

- **Time complexity:** `O(n * k)` for the DP approach. The unlimited-transactions optimization takes `O(n)`.

- **Space complexity:** `O(k)` because we maintain two arrays of size `k + 1`.

## Code

### Python

```python
class Solution(object):
    def maxProfit(self, k, prices):
        n = len(prices)

        if k >= n // 2:
            profit = 0

            for i in range(1, n):
                if prices[i] > prices[i - 1]:
                    profit += prices[i] - prices[i - 1]

            return profit

        buy = [float('-inf')] * (k + 1)
        sell = [0] * (k + 1)

        for price in prices:
            for t in range(1, k + 1):
                buy[t] = max(buy[t], sell[t - 1] - price)
                sell[t] = max(sell[t], buy[t] + price)

        return sell[k]
```

### Python3

```python
class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:

        n = len(prices)

        if k >= n // 2:
            profit = 0

            for i in range(1, n):
                if prices[i] > prices[i - 1]:
                    profit += prices[i] - prices[i - 1]

            return profit

        buy = [float('-inf')] * (k + 1)
        sell = [0] * (k + 1)

        for price in prices:
            for t in range(1, k + 1):
                buy[t] = max(buy[t], sell[t - 1] - price)
                sell[t] = max(sell[t], buy[t] + price)

        return sell[k]
```
