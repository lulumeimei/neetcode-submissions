class Solution:
    def areSentencesSimilar(self, sentence1: List[str], sentence2: List[str], similarPairs: List[List[str]]) -> bool:
        if len(sentence1) != len(sentence2):
            return False
        for p1, p2 in similarPairs:
            if p1 in sentence1 and p2 not in sentence2:
                return False
            elif p1 in sentence2 and p2 not in sentence1:
                return False
            elif p1 not in sentence1 and p2 not in sentence2:
                return False
        return True
