class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [[False]*9 for _ in range(9)]
        cols = [[False]*9 for _ in range(9)]
        cells = [[False]*9 for _ in range(9)]

        for row in range(9):
            for col in range(9):
                if board[row][col] != '.':
                    num = int(board[row][col]) - 1 # deduct 1 to make it 0-indexed
                    cell_index = (row // 3) * 3 + (col // 3) # generate position for the cell 0-8
                    if rows[row][num] or cols[col][num] or cells[cell_index][num]:
                        return False
                    rows[row][num] = cols[col][num] = cells[cell_index][num] = True # set true as seen
        
        return True
