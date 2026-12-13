class Solution:
    def rob(self, nums: List[int]) -> int:
        prevMax,currMax = 0,0
        for num in nums:
            temp = max(num+prevMax, currMax)
            prevMax = currMax
            currMax = temp
        return currMax