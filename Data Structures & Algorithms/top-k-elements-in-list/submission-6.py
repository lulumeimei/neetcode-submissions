import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        res = []
        for num, count in counter.items():
            heapq.heappush(res, (count, num))
            if len(res) > k:
                heapq.heappop(res)
            
        
        return [v[1] for v in res]