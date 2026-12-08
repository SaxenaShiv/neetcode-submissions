class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        mat_rows = len(matrix)
        mat_cols = len(matrix[0])

        l,r = 0 , mat_rows*mat_cols -1
        while l<=r:
            mid = l+(r-l)//2
            row,col = mid // mat_cols, mid % mat_cols
            if target > matrix[row][col]:
                l = mid + 1
            elif target < matrix [row][col]:
                r = mid - 1
            else:
                return True
        return False 
        