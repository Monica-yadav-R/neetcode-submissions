class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        valid = []

        for row in triplets:
            if all(row[i] <= target[i] for i in range(3)):
                valid.append(row)

        if not valid:
            return False

        transpose = [list(row) for row in zip(*valid)]
        res = []

        for i in range(len(transpose)):
            max_val = max(transpose[i])
            res.append(max_val)

        return res == target