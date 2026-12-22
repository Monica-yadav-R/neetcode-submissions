class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = nums[0]
        min_sum = nums[0]
        result = nums[0]
        for i in range(1,len(nums)):
            max_sum = max(nums[i],max_sum+nums[i])
            result = max(result,max_sum)
        return result