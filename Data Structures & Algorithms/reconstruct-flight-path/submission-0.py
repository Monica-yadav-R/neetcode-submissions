import bisect
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        visit = set()
        edges = collections.defaultdict(list)
        for src,des in tickets:
            bisect.insort(edges[src],des)
        stack = ["JFK"]
        itinerary = []
        while stack:
            airport = stack[-1]

            if edges[airport]:
                destination = edges[airport].pop(0)
                stack.append(destination)
            else:
                itinerary.append(stack.pop())
        return itinerary[::-1]