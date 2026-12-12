class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        for s in strs:
            # counter = [0] * 26
            # for c in s:
            #     counter[ord(c) - ord('a')] += 1
            # hash_key = tuple(counter)
            counter = Counter(s)
            hash_key = tuple(sorted(list(counter.items())))
            group[hash_key].append(s)
        
        return list(group.values())