import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        hashmap = {}
        output = []

        for point in points:
            hashmap[tuple(point)] = math.sqrt(
                (0-point[0])**2 + (0-point[1])**2
            )

        sorted_hashmap = dict(
            sorted(hashmap.items(), key=lambda x: x[1])
        )

        for key, value in list(sorted_hashmap.items())[:k]:
            output.append(list(key))

        return output