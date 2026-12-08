class Solution:
    def countElements(self, arr: List[int]) -> int:
        num_set = set(arr)
        
        counted = 0
        for num in num_set:
            if num+1 in num_set:
                counted +=1 
        return counted