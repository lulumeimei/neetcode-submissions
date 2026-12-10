class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_of = {v:i for i,v in enumerate(nums)}
        
        for i, num in enumerate(nums):
            goal = target - num
            if goal in index_of and index_of.get(goal) != i:
                return [i, index_of.get(goal)]
        return []