class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
#1. Count frequencies using a hash map 
        freq_map = {}
        for n in nums:
            freq_map[n] = freq_map.get(n, 0) + 1
#. Create buckets (index = frequency) 
        buckets = [[] for _ in range(len(nums) + 1)] 
        for num, freq in freq_map.items():
            buckets [freq].append(num)
# 3. Pick top K from high to low freq 
        res = []
        for i in range(len(buckets) - 1, 0, -1): 
            for num in buckets[i]: 
                res.append(num)
                if len(res) == k: return res
        return res