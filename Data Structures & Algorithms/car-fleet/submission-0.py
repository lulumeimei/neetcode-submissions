class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # target = 10
        # position = [4,1,0,7]
        # speed = [2,2,1,1]
        # res = [(4,2), (1,2), (0, 1), (7,1)] -> [(7,1), (4,2), (1,2), (0, 1)]


        # stack = []

        # stack = [3]
        # stack = [3, 3] -> [3]
        # stack = [3, 4.5]
        # stack = [3, 4.5, 10]
        # len(stack) = 3
        
        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        stack = []
        for p, s in pair: # Reverse Sorted Order
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)