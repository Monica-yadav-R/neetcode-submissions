from collections import deque
from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        if amount == 0:
            return 0

        q = deque([amount])
        visited = {amount}
        count = 0

        while q:
            for _ in range(len(q)):
                curr = q.popleft()

                for coin in coins:
                    diff = curr - coin

                    if diff == 0:
                        return count + 1

                    if diff > 0 and diff not in visited:
                        visited.add(diff)
                        q.append(diff)

            count += 1

        return -1