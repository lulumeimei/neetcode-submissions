class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = sorted([(p, s) for p, s in zip(position, speed)], reverse=True)
        stack = []
        for p, s in pair:
            eta = (target - p)/s
            stack.append(eta)
            if len(stack) >= 2 and stack[-2] >= stack[-1]:
                stack.pop()
        
        return len(stack)
