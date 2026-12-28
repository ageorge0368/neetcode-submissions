class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        maxArea = 0
        while l < r:
            # width = r - l
            # area = min(heights[l], heights[r]) * (r - l)
            # increment/decrement the one that is smaller than the other
            width = r - l
            area = min(heights[l], heights[r]) * width
            maxArea = max(maxArea, area)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return maxArea