class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        for i, num in enumerate(nums):
            if num > 0:
                break # all remaining are positive cannot add to 0
            
            if i > 0 and num == nums[i - 1]:
                continue # skip duplicate value for first number

            left = i + 1
            right = len(nums) - 1
            
            while left < right:
                total = num + nums[left] + nums[right]
                if total > 0:
                    # move right - 1
                    right -= 1
                elif total < 0:
                    # move left + 1
                    left += 1
                else: # total == 0
                    res.append([num, nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]: 
                        left += 1
        return res