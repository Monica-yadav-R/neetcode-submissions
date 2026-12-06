class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.n = len(nums)
        self.output = []
        self.backtrack(0,[],nums,target)
        return self.output

    def backtrack(self,first,curr,nums,target):
        if sum(curr) > target:
            return
        if sum(curr) == target:
            self.output.append(curr[:])
        for i in range(first,self.n):
            curr.append(nums[i])
            self.backtrack(i,curr,nums,target)
            curr.pop()
           