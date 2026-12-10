class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        min_so_far = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, min_so_far))  # append a tuple, not val

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]

