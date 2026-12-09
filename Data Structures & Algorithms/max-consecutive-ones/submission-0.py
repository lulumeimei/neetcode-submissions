class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = 0
        max_con = 0
        for num in nums:
            if num == 1:
                max_con += 1
                res = max(res, max_con)
            else:
                max_con = 0
        return res