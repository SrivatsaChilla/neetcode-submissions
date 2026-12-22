class Solution:
    def totalNQueens(self, n: int) -> int:
        res = 0
        col = [False] * n
        posDiag = [False] * (2*n)
        negDiag = [False] * (2*n)

        def backtrack(r):
            nonlocal res
            if r == n:
                res+=1
                return
            for c in range(n):
                if col[c] or posDiag[r + c] or negDiag[r - c + n]:
                    continue
                col[c] = True
                posDiag[r + c] = True
                negDiag[r - c + n] = True

                backtrack(r+1)

                col[c] = False
                posDiag[r + c] = False
                negDiag[r - c + n] = False

        backtrack(0)
        return res


