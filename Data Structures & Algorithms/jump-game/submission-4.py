class Solution:
    def canJump(self, nums: List[int]) -> bool:
        dp = [0]*len(nums)
        farthest = 0
        for i in range(len(nums)):
            if i > farthest:
                return False
            farthest = max(farthest,i+nums[i])
            if farthest >= len(nums):
               return True
            dp[farthest] = 1
            i = farthest
        return True if dp[-1] else False