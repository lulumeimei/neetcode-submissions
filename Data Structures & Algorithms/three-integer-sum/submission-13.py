class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() # O(n log n)
        res = []
        for i, a, in enumerate(nums):
            if i==0 and a>0:
                # first index after sorted is positive
                # cannot generate a 0 result with the rest item 
                break
            if i>0 and nums[i-1] == a:
                # skip the same previous number
                # to avoid duplicate entry
                continue
            l, r = i + 1, len(nums) - 1
            while l < r:
                total = a + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    while nums[l] == nums[l-1] and l < r:
                        # skip the same entry (previous element)
                        l += 1
        return res