# 124. Binary Tree Maximum Path Sum

## Intuition

We need to find the maximum path sum in a binary tree. The path can start and end at any node; it does not need to pass through the root.

We use DFS recursion to calculate the maximum path sum from each node.

Negative path sums are ignored because they decrease the total sum. We use `max(0, value)` to ignore negative contributions.

## Approach

1. Use DFS recursion to calculate the maximum gain from each node.
2. Calculate the maximum gain from the left subtree.
3. Calculate the maximum gain from the right subtree.
4. Calculate the current path sum using the current node and both subtree gains.
5. Update the global maximum path sum.
6. Return the current node value plus the maximum of the left and right gains.

We use `maxSum` to store the maximum path sum found so far.

## Complexity

- Time complexity: O(n) — We visit each node exactly once.
- Space complexity: O(h) — Recursion stack space, where h is the height of the tree. In the worst case, it is O(n).

## Code

```python
class Solution:
    def maxPathSum(self, root):
        self.maxSum = float('-inf')

        def maxGain(node):
            if node is None:
                return 0

            left = max(0, maxGain(node.left))
            right = max(0, maxGain(node.right))

            currentSum = node.val + left + right

            self.maxSum = max(self.maxSum, currentSum)

            return node.val + max(left, right)

        maxGain(root)

        return self.maxSum
```
