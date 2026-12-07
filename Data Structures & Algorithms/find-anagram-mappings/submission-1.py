class Solution:
    def anagramMappings(self, nums1: List[int], nums2: List[int]) -> List[int]:
        mapping = {}
        for i, num in enumerate(nums2):
            mapping[num] = i
        
        res = []
        for num in nums1:
            res.append(mapping.get(num))
        return res