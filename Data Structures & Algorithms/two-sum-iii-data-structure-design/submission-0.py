from collections import Counter
class TwoSum:
    def __init__(self):
        self.counts = Counter()
    def add(self, number: int) -> None:
        self.counts[number] += 1
    def find(self, value: int) -> bool:
        for num, count in self.counts.items():
            target = value - num
            if target != num:
                if target in self.counts:
                    return True
            elif count > 1:
                return True
        return False
