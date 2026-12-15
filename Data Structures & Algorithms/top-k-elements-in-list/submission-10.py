class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = [[] for _ in range(len(nums)+1)] 
        count_dic = Counter(nums)
        for num, count in count_dic.items():
            counter[count].append(num)
        res = []
        for i in range(len(counter)-1,-1,-1):
            if counter[i]:
                for num in counter[i]:
                    res.append(num)
                    if len(res) == k:
                        return res
        return res


            
        
        
