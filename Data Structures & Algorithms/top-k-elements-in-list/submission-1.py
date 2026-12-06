from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        k_elements = Counter(nums)
        counts = sorted(k_elements,reverse=True,key=k_elements.get)
        res = []
        for i in range(k):
            res.append(counts[i])
        return res
        