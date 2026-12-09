class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        index_of = {}
        for i, num in enumerate(numbers):
            index_of[num] = i
        
        for i, num in enumerate(numbers):
            goal = target - num
            if goal in index_of and index_of.get(goal) != i:
                return [i+1, index_of.get(goal)+1]
        return []