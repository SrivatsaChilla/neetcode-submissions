class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for index, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                sTemp, sIndex = stack.pop()
                res[sIndex] = index-sIndex
            stack.append([temp, index])
        return res