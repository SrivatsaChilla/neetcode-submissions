class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = {}
        res, maxcount = 0,0
        for n in nums:
            hashmap[n] = 1+hashmap.get(n,0)
            if hashmap[n] > maxcount:
                res = n
            maxcount = max(hashmap[n], maxcount)
        return res
