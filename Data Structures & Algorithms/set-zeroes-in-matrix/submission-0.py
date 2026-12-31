class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        arr = []
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    arr.append((i,j))
        for ro,col in arr:
            for j in range(len(matrix[0])):
                matrix[ro][j] = 0
            for i in range(len(matrix)):
                matrix[i][col] = 0
     
