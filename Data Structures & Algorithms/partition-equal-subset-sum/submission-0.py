class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums) // 2
        if sum(nums) % 2:
            return False
        
        dp = set()
        dp.add(0)

        for i in range(len(nums)-1,-1,-1):
            nextDP = set()
            for t in dp:
                if (nums[i]+t) == target:
                    return True
                nextDP.add(t+nums[i])
                nextDP.add(t)
            dp = nextDP
        return True if target in dp else False


        