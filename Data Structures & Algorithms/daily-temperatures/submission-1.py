class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # (temperature, index) pair

        for idx, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                stackTemp, stackIdx = stack.pop()
                res[stackIdx] = idx - stackIdx
            stack.append((temp, idx))
        return res

# idx=0, temp=30, stack = [(30, 0)], res = [0, 0, 0, 0, 0, 0, 0]
# idx=1, temp=38, stack = [(38, 1)], res = [1, 0, 0, 0, 0, 0, 0]
# idx=2, temp=30, stack = [(38, 1), (30, 2)], res = [1, 0, 0, 0, 0, 0, 0]
# idx=3, temp=36, stack = [(38, 1), (36, 3)], res = [1, 0, 1, 0, 0, 0, 0]
# idx=4, temp=35, stack = [(38, 1), (36, 3), (35, 4)], res = [1, 0, 1, 0, 0, 0, 0]
# idx=5, temp=40, stack = [(40, 5)], res = [1, 4, 1, 2, 1, 0, 0]
# idx=6, temp=28, stack = [(40, 5), (28, 6)], res = [1, 4, 1, 2, 1, 0, 0]