class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import heapq
        counter = Counter(nums)
        res  = sorted([(count, num) for num,count in counter.items()], key=lambda p: (p[0], p[1]), reverse = True)
        return [v[1] for v in res][:k]
