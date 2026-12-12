class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort(key=abs, reverse=True)

        return 100000 * abs(nums[0]) * abs(nums[1])
