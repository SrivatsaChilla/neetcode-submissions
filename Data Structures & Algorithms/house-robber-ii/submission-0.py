class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.steal(nums[1:]),self.steal(nums[:-1]))
        
    def steal(self, nums):
        prevMax,currMax = 0,0
        for num in nums:
            temp = max(num+prevMax, currMax)
            prevMax = currMax
            currMax = temp
        return currMax