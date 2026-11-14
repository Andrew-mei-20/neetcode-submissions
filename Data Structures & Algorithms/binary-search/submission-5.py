class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)-1

        mid = math.floor((left + right)/2)

        while(left <= right):
            print(left, right)
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                #search right
                left = mid + 1
                mid = math.floor((left + right)/2)
            elif nums[mid] > target:
                right = mid - 1
                mid = math.floor((left + right)/2)
            
        return -1