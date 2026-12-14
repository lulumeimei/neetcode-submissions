class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counter = defaultdict(int)
        for ch in s:
            counter[ch] += 1
        for ch in t:
            if ch not in counter or counter.get(ch)<=0:
                return False
            counter[ch] -= 1
        return True