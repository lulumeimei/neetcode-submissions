class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        sorted_nums = sorted(nums)
        cur = sorted_nums[0]
        for i in range(1, len(sorted_nums)):
            if cur+1 != sorted_nums[i]:
                return False
            cur += 1
        return cur == sorted_nums[-1]
