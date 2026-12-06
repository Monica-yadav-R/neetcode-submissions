class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        digit_values = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        values = []
        for digit in digits:
            values.append(digit_values[digit])
        output = []
        curr = []
        def backtrack(index):
            if index == len(values):
                output.append("".join(curr))
                return
            for char in values[index]:
                curr.append(char)
                backtrack(index+1)
                curr.pop()
        backtrack(0)
        return output