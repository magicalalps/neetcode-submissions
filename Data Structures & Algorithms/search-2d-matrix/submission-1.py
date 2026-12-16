class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        print(f"rows = {rows}, cols = {cols}")

        target_row = -1

        lo, hi = 0,rows-1

        while lo <= hi:
            mid = lo + (hi - lo)//2
            print(mid)

            if matrix[mid][0] <= target and matrix[mid][cols-1] >= target:
                target_row = mid
                break
            elif matrix[mid][0] > target:
                hi = mid - 1
            else:
                lo = mid + 1

        print(target_row)

        if target_row == -1:
            return False

        lo, hi = 0,cols-1

        while lo <= hi:
            mid = lo + (hi - lo)//2
            if matrix[target_row][mid] == target:
                return True
            elif matrix[target_row][mid] > target:
                hi = mid - 1
            else:
                lo = mid + 1
        return False
                