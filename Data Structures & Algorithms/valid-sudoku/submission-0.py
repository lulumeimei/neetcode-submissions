class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [[False] * 9 for _ in range(9)] 
        cols = [[False] * 9 for _ in range(9)] 
        tables = [[False] * 9 for _ in range(9)] 

        for row in range(9):
            for col in range(9):
                if board[row][col] != ".":
                    num = int(board[row][col]) - 1
                    cell_idx = (row // 3) * 3 + (col//3)

                    if rows[row][num] or cols[col][num] or tables[cell_idx][num]:
                        return False
                    rows[row][num] = cols[col][num] = tables[cell_idx][num] = True
        
        return True