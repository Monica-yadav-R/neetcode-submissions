from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        if endWord not in wordList:
            return 0

        queue = deque([(beginWord, 1)])
        visit = set()
        visit.add(beginWord)

        def differByOne(word1, word2):
            count = 0

            for i in range(len(word1)):
                if word1[i] != word2[i]:
                    count += 1

            return count == 1

        while queue:
            word, diff = queue.popleft()

            if word == endWord:
                return diff

            for curr in wordList:

                if curr not in visit and differByOne(word, curr):
                    visit.add(curr)
                    queue.append((curr, diff + 1))

        return 0