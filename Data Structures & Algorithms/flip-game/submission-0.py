from collections import deque
class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:
        res = []
        window = deque(maxlen=2)
        for i in range(len(currentState)):
            window.append(currentState[i])
            if len(window) == 2 and window[0] == window[1]:
                # if it is a "-"
                if window[0] == "-":
                    res.append(f"{s[:i-1]}++{s[i+1:]}")
                # else is "+"
                else:
                    res.append(f"{s[:i-1]}--{s[i+1:]}")

        return list(set(res))
