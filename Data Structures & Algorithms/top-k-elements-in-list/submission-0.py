class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        frequency = [[] for i in range (len(nums)+1)]
        for n in nums:
            hashmap[n] = 1 + hashmap.get(n,0)
        for n, c in hashmap.items():
            frequency[c].append(n)
        res = []
        for i in range (len(frequency)-1, 0,-1):
            for n in frequency[i]:
                res.append(n)
                if len(res) == k:
                    return res