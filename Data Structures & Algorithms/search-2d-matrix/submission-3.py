class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # given a mxn 2-d integer matrix
        # target
        # non decreasing order
        # first integer of every row is > than last integer of
        lo_y, hi_y = 0, len(matrix) - 1
        chosen = []
        while lo_y <= hi_y:
            mid_y = (lo_y + hi_y) // 2
            if matrix[mid_y][0] <= target <= matrix[mid_y][len(matrix[0]) - 1]:
                chosen = matrix[mid_y]
                break
            elif matrix[mid_y][0] > target:
                hi_y = mid_y - 1
            elif matrix[mid_y][0] < target:
                lo_y = mid_y + 1
            else: 
                return False
        lo_x, hi_x = 0, len(chosen) - 1
        while lo_x <= hi_x:
            mid_x = (lo_x + hi_x) // 2
            if chosen[mid_x] == target:
                return True
            elif chosen[mid_x] > target:
                hi_x = mid_x - 1
            elif chosen[mid_x] < target:
                lo_x = mid_x + 1
        return False
