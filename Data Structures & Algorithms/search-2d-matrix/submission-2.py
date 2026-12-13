class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
            
        ROWS, COLS = len(matrix), len(matrix[0])
        l, r = 0, ROWS * COLS - 1
        
        while l <= r:
            mid = (l + r) // 2
            mid_val = matrix[mid // COLS][mid % COLS]
            
            if target == mid_val:
                return True
            elif target < mid_val:
                r = mid - 1
            else:
                l = mid + 1
                
        return False