class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)

        for s in strs:
            counter = [0] * 26
            for c in s:
                idx = ord(c) - ord('a')
                counter[idx] += 1
            hash_key = tuple(counter)
            group[hash_key].append(s)
        return list(group.values())