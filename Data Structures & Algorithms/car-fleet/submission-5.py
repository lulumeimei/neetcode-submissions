class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # position: [1,4]
        # speed: [3,2]
        # target: 10
        pairs = [(p, s) for p, s in zip(position, speed)] # [(1,3), (4,2)]
        
        # reverse it so that the position closest the the destination is in front
        pairs.sort(reverse = True) # [(4,2), (1,3)]

        res = []
        for p, s in pairs:
            time_taken = (target - p)/s
            res.append(time_taken)
            if len(res)>=2 and res[-1] <= res[-2]:
                res.pop()
            
        
        return len(res)

        # res = [3]
        # res = [3, 3]