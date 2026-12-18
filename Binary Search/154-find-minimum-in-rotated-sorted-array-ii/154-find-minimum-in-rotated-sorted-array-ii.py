
class Solution(object):
    def findMin(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] < nums[right]:
                right = mid
            elif nums[mid] > nums[right]:
                left = mid + 1
            else:
                right -= 1

        return nums[left]


if __name__ == "__main__":
    solution = Solution()

    nums = [2, 2, 2, 0, 1]

    result = solution.findMin(nums)

    print("Minimum Element:", result)
