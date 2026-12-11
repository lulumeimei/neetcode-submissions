class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
         
        for o in operations:
            if o == 'C':
                stack.pop()
            elif o == 'D':
                stack.append(stack[-1]*2)
            elif o == '+':
                b = stack[-1]
                a = stack[-2]
                stack.append(a+b)
            else:
                stack.append(int(o))
    
        return sum(stack)
                    
