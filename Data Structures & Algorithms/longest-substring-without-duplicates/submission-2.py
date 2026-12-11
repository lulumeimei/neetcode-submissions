class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        maxL = 0
        l = 0
        for r, c in enumerate(s):
            if c in last and last[c] >= l:
                l = last[c] + 1
            last[c] = r
            maxL = max(maxL, r - l + 1)
        
        return maxL