class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        res = 0
        while l < r:
            area = (r - l) * min(heights[l], heights[r]) # width * height
            res = max(res, area)
            if heights[l] < heights[r]: 
                l += 1 # move left to right, to increase the area (left = current bottleneck)
            else:
                r -= 1 # move right to left, because right's height is bottleneck
        return res