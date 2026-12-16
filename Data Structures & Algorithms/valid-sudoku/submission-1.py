class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        s =set()
        for i in range(9):
            for j in range(9):
                if board[i][j] != '.' and board[i][j] in s:
                    return False
                else:
                    s.add(board[i][j])
            s.clear()
        
        for i in range(9):
            for j in range(9):
                if board[j][i] != '.' and board[j][i] in s:
                    return False
                else:
                    s.add(board[j][i])
            s.clear()

        for i in range(3):
            for j in range(3):
                for k in range(3):
                    for m in range(3):
                        if board[i*3+k][j*3+m] != '.' and board[i*3+k][j*3+m] in s:
                            return False
                        else:
                            s.add(board[i*3 + k][j*3 + m])
                s.clear()

        return True