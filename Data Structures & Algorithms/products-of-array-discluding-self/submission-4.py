class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod_no_zero = 1
        zeros = 0
        for num in nums:
            if num == 0:
                zeros += 1
            else:
                prod_no_zero *= num
        
        if zeros > 1:
            return [0] * len(nums)
        
        res = []
        for num in nums:
            if zeros == 1:
                # only the zero's index gets the product; everyone else gets 0
                res.append(prod_no_zero if num == 0 else 0)
            else:
                res.append(prod_no_zero // num)
        return res
