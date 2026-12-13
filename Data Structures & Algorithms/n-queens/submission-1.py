class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        col = set()
        PosDia = set() #row-col
        NegDia = set() #row+col
        Board = [["."] * n for i in range(n)]
        res = []

        def backtrack(r):
            if r ==n:
                res.append(["".join(row) for row in Board])
                return
            for i in range(n):
                if i in col or (r+i) in NegDia or (r-i) in PosDia:
                    continue
                col.add(i)        #add the values to sets
                PosDia.add(r-i)
                NegDia.add(r+i)
                Board[r][i] = "Q"
                backtrack(r+1)    #call next row

                col.remove(i)     #remove the values from sets
                PosDia.remove(r-i)
                NegDia.remove(r+i)
                Board[r][i] = "."

        backtrack(0)
        return res