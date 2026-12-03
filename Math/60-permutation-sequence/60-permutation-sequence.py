
class Solution(object):
    def getPermutation(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: str
        """

        nums = []
        fact = 1

        # Step 1: Create numbers and calculate factorial
        for i in range(1, n):
            fact *= i
            nums.append(i)

        nums.append(n)

        # Step 2: Convert k into zero-based indexing
        k -= 1

        ans = ""

        # Step 3: Find each digit
        while True:

            index = k // fact

            ans += str(nums[index])

            nums.pop(index)

            if not nums:
                break

            k %= fact

            fact //= len(nums)

        return ans
