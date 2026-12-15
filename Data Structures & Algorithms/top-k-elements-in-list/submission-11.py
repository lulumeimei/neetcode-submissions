class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums)+1)] 
        count_dic = Counter(nums)
        for num, count in count_dic.items():
            buckets[count].append(num)
        res = []
        for i in range(len(buckets)-1,-1,-1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
        return res


            
        
        
