class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #rows
        for row in board:
            unique = set()
            for n in row:
                if n == ".":
                    continue
                if n in unique:
                    return False
                else:
                    unique.add(n)
        

        #columns
        for j in range(len(board)):
            unique = set()
            for i in range(len(board)):
                if board[i][j] == ".":
                    continue
                if board[i][j] in unique:
                    return False
                else:
                    unique.add(board[i][j])
        
         
        # 3x3 boxes
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                unique = set()
                for r in range(box_row, box_row + 3):
                    for c in range(box_col, box_col + 3):
                        if board[r][c] == ".":
                            continue
                        if board[r][c] in unique:
                            return False
                        unique.add(board[r][c])

        return True


                