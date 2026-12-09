class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        index_of = {} # this dict store the number to index pair
        for i in range(len(numbers)):
            index_of[numbers[i]] = i # number to index pair store to index_of

        
        for i in range(len(numbers)):
            goal = target - numbers[i] # target = x + numbers[i], x = target - numbers[i]
            # check if the goal number in the dict
            # and the index is not the same as current index
            if goal in index_of and index_of.get(goal) != i:
                # convert to 1-indexed (start with 1)
                return [i+1, index_of.get(goal) + 1]
        
        return []