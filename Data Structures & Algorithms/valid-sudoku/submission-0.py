class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        hr = [set() for _ in range(9)]
        hc = [set() for _ in range(9)]
        hsq = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                x = board[r][c]

                if x == '.':
                    continue

                if x in hr[r]:
                    return False
                hr[r].add(x)

                if x in hc[c]:
                    return False
                hc[c].add(x)
                
                sq = 3*(r//3) + (c//3)
                if x in hsq[sq]:
                    return False
                hsq[sq].add(x)
        
        return True