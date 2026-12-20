class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        s = ""
        for num in digits:
            s+=str(num)
        incr = str(int(s) +1)
        res = []
        for sr in incr:
            res.append(int(sr))
        return res
