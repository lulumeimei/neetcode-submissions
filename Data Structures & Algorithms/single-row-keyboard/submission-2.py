class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        key_index = {}
        for i, c in enumerate(keyboard):
            key_index[c] = i
        
        total_cost = 0
        prev = 0
        for c in word:
            total_cost += abs(key_index[c] - prev)
            prev = key_index[c]
        
        return total_cost