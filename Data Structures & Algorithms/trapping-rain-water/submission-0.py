class Solution:
    def trap(self, height: List[int]) -> int:
        #sweep left to right to create an array of all largest heights left of i
        #sweep right to left to create an array of all largest heights right of i 
        #final array should store the height of the water column at i
        #iterate once over the array and sum final[i] - height[i]
        lefts = [0] * len(height)
        leftMax = 0
        for i, h in enumerate(height):
            lefts[i] = leftMax
            if h > leftMax:
                leftMax = h

        rights = [0] * len(height)
        rightMax = 0
        for i, h in enumerate(reversed(height)):
            rights[i] = rightMax
            if h > rightMax:
                rightMax = h
        rights2 = list(reversed(rights))

        total = 0
        for i in range(len(height)):
            if height[i] < min(lefts[i], rights2[i]):
                total += min(lefts[i], rights2[i]) - height[i]
        
        return total