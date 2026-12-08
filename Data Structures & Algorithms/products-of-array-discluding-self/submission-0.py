class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1] * len(nums)
        
        prefix = 1
        for i, num in enumerate(nums):
            left[i] = prefix
            prefix *= num

        right = [1] * len(nums)
        postfix = 1
        for i in range(len(nums)-1,-1,-1):
            right[i] *= postfix
            postfix *= nums[i]
        
        res = []
        for x1,x2 in zip(left, right):
            res.append(x1 * x2)
        
        return res