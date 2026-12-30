class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        result = False
        tRow = 0
        for n in range(len(matrix)):
            if matrix[n][0] <= target:
                tRow = n
            else:
                break
        
        if tRow < 0:
            return result
        
        for m in matrix[tRow]:
            if target == m:
                result = True
                break
            if target < m:
                break
        return result



#   [ 1 2 3 ]
#   [ 4 5 6 ]
#   [ 7 8 9 ]   target = 5
#   pos[i][0] > target
#   pos[i-1][x]
#