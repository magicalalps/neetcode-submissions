class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            d = {}
            for j in range(9):
                if board[i][j] != "." and board[i][j] in d:
                    return False
                else:
                    d[board[i][j]] = d.get(board[i][j],0)+1
        for i in range(9):
            d = {}
            for j in range(9):
                if board[j][i] != "." and board[j][i] in d:
                    return False
                else:
                    d[board[j][i]] = d.get(board[j][i],0)+1
        for i in range(3):
            for j in range(3):
                d = {}
                for k in range(3):
                    for m in range(3):
                        if board[k+i*3][m+j*3] != "." and board[k+i*3][m+j*3] in d:
                            return False
                        else:
                            d[board[k+i*3][m+j*3]] = d.get(board[k+i*3][m+j*3],0)+1
        return True
        