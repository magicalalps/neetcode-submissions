class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix) #no of rows
        m = len(matrix[0]) #no of columns

        #rows
        l = 0
        r = n-1
        row_num = -1
        while l <= r:
            mid = (l+r)//2 
            if target > matrix[mid][m-1]:
                l = mid + 1
            elif target < matrix[mid][0]:
                r = mid - 1
            elif target >= matrix[mid][0] and target <= matrix[mid][m-1]:
                row_num = mid
                break
            else:
                return False
        
        # print(row_num)
        #column
        l = 0
        r = m-1
        col_num = -1
        while l <= r:
            mid = (l+r)//2 
            print(mid)
            if target == matrix[row_num][mid]:
                return True
            elif target > matrix[row_num][mid]:
                l = mid + 1
            else:
                r = mid - 1
        return False
            
                