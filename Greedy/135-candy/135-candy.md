
# 135. Candy

## Intuition

We need to distribute candies to children based on their ratings while following two rules:

1. Every child must receive at least one candy.
2. A child with a higher rating than their neighbor must receive more candies.

We need to find the minimum total number of candies.

We can solve this problem using a Two-Pass Greedy Algorithm.

## Approach

1. Initialize a `candies` array with `1` for every child because everyone must receive at least one candy.
2. **Left to Right:** If the current child's rating is greater than the previous child's rating, give the current child one more candy than the previous child.
3. **Right to Left:** If the current child's rating is greater than the next child's rating, update their candies using `max()` to preserve the previous assignment.
4. Calculate and return the total number of candies.

## Complexity

- Time complexity:
  $$O(n)$$

- Space complexity:
  $$O(n)$$

## Code

### Python

```python
class Solution(object):
    def candy(self, ratings):
        n = len(ratings)
        candies = [1] * n

        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        return sum(candies)
```

### Python3

```python
class Solution:
    def candy(self, ratings: list[int]) -> int:
        n = len(ratings)
        candies = [1] * n

        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        return sum(candies)
```
