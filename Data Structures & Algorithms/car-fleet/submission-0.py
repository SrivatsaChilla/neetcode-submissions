class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = {}
        stack = []
        for i in range(len(position)):
            pair[position[i]] = speed[i]
        for p,s in sorted(pair.items())[::-1]:
            time = (target-p)/s
            stack.append(time)
            if len(stack) >=2 and stack[-1] <=stack[-2]:
                stack.pop()

        return len(stack)


        