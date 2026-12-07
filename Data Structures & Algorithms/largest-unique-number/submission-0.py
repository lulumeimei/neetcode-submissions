class Solution:
    def largestUniqueNumber(self, nums: List[int]) -> int:
        counter = defaultdict(int)
        for num in nums:
            counter[num] += 1
        
        sorted(counter, reverse=True)
        
        cur_max = -1 
        for num, count in counter.items():
            if count == 1:
                cur_max = max(cur_max, num)
        
        return cur_max
            