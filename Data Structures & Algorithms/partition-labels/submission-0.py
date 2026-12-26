# class Solution:
#     def partitionLabels(self, s: str) -> List[int]:
#         hashmap = {}
#         for ch in s:
#             hashmap[ch] = (s.find(ch),s.rfind(ch))
#         overlap = []
#         for key,val in hashmap.items():
#             overlap.append(list(val))
#         overlap = sorted(overlap,key= lambda x:x[1])
#         out = []
#         for i in range(1,len(overlap)):
#             if overlap[i][0] == overlap[i][1]:
#                 out.append(1)
#             else:
#                 last = overlap[i-1]
#                 if last[1] > overlap[i][0]:
#                     out.append(len(s[last[0]:overlap[i][1]+1]))
#         return out

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        hashmap = {}

        for ch in set(s):
            hashmap[ch] = (s.find(ch), s.rfind(ch))

        overlap = []

        for key, val in hashmap.items():
            overlap.append(list(val))

        # Sort intervals by starting position
        overlap = sorted(overlap, key=lambda x: x[0])

        out = []
        merged = []

        for i in range(len(overlap)):
            if not merged or overlap[i][0] > merged[-1][1]:
                merged.append(overlap[i])
            else:
                merged[-1][1] = max(merged[-1][1], overlap[i][1])

        for start, end in merged:
            out.append(end - start + 1)

        return out