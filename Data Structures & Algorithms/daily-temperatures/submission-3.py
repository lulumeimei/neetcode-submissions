class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][1]:
                curI, curTemp = stack.pop()
                res[curI] = i - curI
            stack.append((i, temp))
        return res