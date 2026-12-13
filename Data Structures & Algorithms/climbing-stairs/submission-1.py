class Solution:
    def climbStairs(self, n: int) -> int:
        fib2, fib1 = 1,1

        for i in range(n-1):
            temp = fib2
            fib2 += fib1
            fib1 = temp
        
        return fib2