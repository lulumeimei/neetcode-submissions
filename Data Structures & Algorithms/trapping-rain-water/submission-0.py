class Solution:
    def trap(self, height: List[int]) -> int:
        left = []
        leftMax = 0
        for num in height:
            left.append(leftMax)
            leftMax = max(leftMax, num)
        
        right = [0] * len(height)
        rightMax = 0
        for i in range(len(height) -1, -1, -1):
            right[i] = rightMax
            rightMax = max(rightMax, height[i])
        
        res = 0
        for i, cur_height in enumerate(height):
            trap_count = min(left[i], right[i]) - cur_height
            if trap_count > 0:
                res += trap_count
        return res
        