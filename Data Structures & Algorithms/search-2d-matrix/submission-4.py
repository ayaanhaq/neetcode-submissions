class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left=0
        right=len(matrix)-1

        while left<=right:
            mid=(left+right)//2

            if target in matrix[mid]:
                return True
            elif target<matrix[mid][0]:
                right-=1
            else:
                left+=1
        return False