class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) -1

        row = 0
        mid = math.floor((left + right)/2)
        while(left <= right):
            if matrix[mid][0] == target:
                return True
            elif matrix[mid][0] < target: 
                left = mid + 1
                mid = math.floor((left + right)/2)
                row = mid
            else:
                right = mid - 1
                mid = math.floor((left + right)/2)
                row = mid
        
        print(row)
        left2 = 0
        right2 = len(matrix[0]) -1
        mid2 = math.floor((left2 + right2)/2)
        while(left2 <= right2):
            if matrix[row][mid2] == target:
                return True
            elif matrix[row][mid2] < target: 
                left2 = mid2 + 1 
                mid2 = math.floor((left2 + right2)/2)
            else:
                right2 = mid2 - 1
                mid2 = math.floor((left2 + right2)/2)

        return False