class Solution:
    def rob(self, nums: List[int]) -> int:
         # Edge case: only one house
        if len(nums) == 1:
            return nums[0]
        
        # Use helper for linear robbing
        def helper(arr):
            rob1, rob2 = 0, 0
            for n in arr:
                newRob = max(rob1 + n, rob2)
                rob1 = rob2
                rob2 = newRob
            return rob2
        
        # Case 1: rob houses from index 1 to end
        # Case 2: rob houses from start to index n-2
        return max(helper(nums[1:]), helper(nums[:-1]))
        
        