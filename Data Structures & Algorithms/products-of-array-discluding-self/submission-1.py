class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            left[i] = prefix
            prefix *= nums[i]
        
        right = [1] * len(nums)
        postfix = 1
        for i in range(len(nums)-1,-1,-1):
            right[i] *= postfix
            postfix *= nums[i]
        
        res = []
        for l, r in zip(left, right):
            res.append(l*r)
        
        return res
