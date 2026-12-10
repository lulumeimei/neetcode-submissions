class Solution:
    def isValid(self, s: str) -> bool:
        ps = []
        lookup = {"[": "]", "{": "}", "(": ")"}
         
        for i in range(len(s)):
            if s[i] in lookup:
                ps.append(s[i])
            elif ps:
                if lookup.get(ps[-1]) == s[i]:
                    ps.pop()
                else:
                    return False
            else:
                return False
            
        return True if not ps else False

            