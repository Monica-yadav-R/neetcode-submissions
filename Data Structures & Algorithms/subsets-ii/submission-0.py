class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        self.n = len(nums)
        self.output = []
        self.backtrack(0,[],nums)
        return self.output

    def backtrack(self,first,curr,nums):
        if curr not in self.output:
            self.output.append(sorted(curr[:]))
        for i in range(first,self.n):
            curr.append(nums[i])
            self.backtrack(i+1,sorted(curr),nums)
            curr.pop()
