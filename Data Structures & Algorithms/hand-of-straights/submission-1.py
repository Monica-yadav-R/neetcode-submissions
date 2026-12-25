from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize:
            return False
        count = Counter(hand)
        hand.sort()
        for num in hand:
            if count[num]:
                for i in range(groupSize):
                    if not count[num+i]:
                        return False
                    count[num+i] -=1

        for key,values in count.items():
            if values > 0:
                return False
        return True