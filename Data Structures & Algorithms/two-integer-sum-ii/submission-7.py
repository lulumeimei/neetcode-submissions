class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            curSum = numbers[left] + numbers[right]

            if curSum > target:
                # move right - 1 to decrease (approach target)
                right -= 1
            elif curSum < target:
                # move left + 1 to increase (approach target)
                left += 1
            else:
                return [left+1, right + 1]
        
        return []