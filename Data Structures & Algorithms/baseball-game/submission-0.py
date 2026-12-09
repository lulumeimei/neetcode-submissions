class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for o in operations:
            if o == "+":
                res = record[-1] + record[-2]
                record.append(res)
            elif o == "C":
                record.pop()
            elif o == "D":
                res = 2 * record[-1]
                record.append(res)
            else:
                record.append(int(o))
        return sum(record)
                