class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        cur_rate = r
        while l <= r:
            rate = (l + r) // 2
            hour = 0
            for p in piles:
                hour += math.ceil(p/rate)
            if hour <= h:
                r = rate - 1
                cur_rate = min(cur_rate, rate)
            else:
                l = rate + 1
        return cur_rate



        