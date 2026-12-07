class Solution:
    def largestUniqueNumber(self, nums: List[int]) -> int:
        counter = defaultdict(int)
        for num in nums:
            counter[num] += 1
        
        counter = dict(sorted(counter.items(), reverse=True, key=lambda p: p[0]))

        
        for num, count in counter.items():
            if count == 1:
                return num
        
        return -1
            