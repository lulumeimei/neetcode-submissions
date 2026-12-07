class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not len(s):
            return True
        if not len(t):
            return False
        s_ptr = 0
        t_ptr = 0
        while s_ptr < len(s) - 1 and t_ptr < len(t) - 1:
            if s[s_ptr] == t[t_ptr]:
                s_ptr += 1
            t_ptr += 1
        return s_ptr == len(s) - 1

