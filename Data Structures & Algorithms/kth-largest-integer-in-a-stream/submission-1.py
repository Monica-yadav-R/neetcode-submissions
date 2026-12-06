class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.output = []
        self.output.extend(sorted(nums))

    def add(self, val: int) -> int:
        self.output.append(val)
        final_sort = sorted(self.output)
        return final_sort[-self.k]