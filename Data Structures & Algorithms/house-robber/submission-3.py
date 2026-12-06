class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums: return 0
        prev2, prev1 = 0, 0
        for x in nums:
            new_val = max(prev1, prev2 + x)
            prev2 = prev1
            prev1 = new_val
        return prev1