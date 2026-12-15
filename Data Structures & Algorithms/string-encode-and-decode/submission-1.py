class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs) # O(n)
        # ["Hello", "World"] -> "5#Hello5#World"

    def decode(self, s: str) -> List[str]:
        res = []
        l = 0
        while l < len(s):
            r = l + 1
            while s[r] != '#':
                r += 1
            length = int(s[l:r])
            word = s[r+1: r+length+1]
            res.append(word)
            l = r + length + 1
        return res
