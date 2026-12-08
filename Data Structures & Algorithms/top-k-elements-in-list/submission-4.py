class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import heapq
        counter = Counter(nums)
        res = []
        for num, count in counter.items():
            heapq.heappush(res, (count, num))
            if len(res) > k:
                heapq.heappop(res)
        
        return [p[1] for p in res]
        
