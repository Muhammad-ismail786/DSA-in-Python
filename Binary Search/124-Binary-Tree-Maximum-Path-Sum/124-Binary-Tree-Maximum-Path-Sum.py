
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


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


if __name__ == "__main__":
    root = TreeNode(-10)

    root.left = TreeNode(9)
    root.right = TreeNode(20)

    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    solution = Solution()

    print("Maximum Path Sum:", solution.maxPathSum(root))
