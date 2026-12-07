class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        key_index = {}
        for i, c in enumerate(keyboard):
            key_index[c] = i
        
        j = 0
        total_cost = 0
        cur_idx = 0
        while j < len(word):
            char = word[j]
            total_cost += abs(key_index[char] - cur_idx)
            cur_idx = key_index[char]
            j+=1
        
        return total_cost