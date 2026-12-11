class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        import heapq
        heap = []
        for x, y in points:
            distance = ((x-0)**2 + (y-0)**2)**1/2
            heapq.heappush(heap, (distance*-1, [x, y]))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [v[1] for v in heap]