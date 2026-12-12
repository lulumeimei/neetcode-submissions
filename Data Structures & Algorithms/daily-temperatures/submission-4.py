class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # index_temp = [(i, temp) for i, temp in enumerate(temperatures)]

        res = [0] * len(temperatures)
        stack = []
        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][1]:
                tempIdx, temp = stack.pop()
                res[tempIdx] = i - tempIdx
            stack.append((i, temperatures[i]))
        
        return res