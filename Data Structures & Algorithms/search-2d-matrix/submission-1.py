class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            l,r = 0, len(row)-1
            while l<=r:
                mid = (l+r)//2
                if target == row[mid]:
                    return True
                elif target < row[mid]:
                    r=mid-1
                elif target > row[mid]:
                    l=mid+1
        return False
