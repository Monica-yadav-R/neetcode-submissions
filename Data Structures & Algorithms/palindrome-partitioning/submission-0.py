
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        self.n = len(s)
        self.output = []

        def backtrack(first, curr):
            if first == self.n:
                self.output.append(curr.copy())
                return

            for i in range(first, self.n):
                string = s[first:i+1]

                if string == string[::-1]:
                    curr.append(string)

                    backtrack(i+1, curr)

                    curr.pop()

        backtrack(0, [])
        return self.output
