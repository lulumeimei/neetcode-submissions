class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pair = {num: i for i, num in enumerate(nums)}
        for i, num in enumerate(nums):
            goal = target - num
            if goal in pair and pair.get(goal) != i:
                return [i, pair.get(goal)]
        
        return []