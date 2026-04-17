class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i = len(matrix) - 1
        while i >= 0:
            print(matrix[i][0])
            if target == matrix[i][0]:
                return True
            elif target > matrix[i][0]:
                for j in range(len(matrix[i])):
                    if matrix[i][j] == target:
                        return True
                return False
            elif target < matrix[i][0]:
                i -= 1
        return False
            
        