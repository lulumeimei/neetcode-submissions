import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        res = []
        for num, count in count.items():
            heapq.heappush(res, (count, num))
            if len(res) > k:
                heapq.heappop(res)
        
        return [v[1] for v in res]
        