class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        self.n = len(candidates)
        self.output = []
        self.backtrack(0,[],sorted(candidates),target)
        return self.output
    def backtrack(self,first,curr,candidates,target):

        if sum(curr) > target:
            return

        if sum(curr) == target:
            self.output.append(curr.copy())
            return
            
        for i in range(first,self.n):
            if i > first and candidates[i] == candidates[i-1]:
                continue

            if candidates[i] > target - sum(curr):
                break

            curr.append(candidates[i])
            self.backtrack(i+1,curr,candidates,target)
            curr.pop()