class MinStack:

    def __init__(self):
        self.nums = [] # (num, cur_min)

    def push(self, val: int) -> None:
        cur_min = min(self.nums[-1][1], val) if self.nums else val
        self.nums.append((val, cur_min))
        

    def pop(self) -> None:
        self.nums.pop()
        

    def top(self) -> int:
        return self.nums[-1][0]
        

    def getMin(self) -> int:
        return self.nums[-1][1]
        
