class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            seen = []
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] not in seen:
                    seen.append(board[i][j])
                else:
                    return False
        
        for j in range(9):
            seen = []
            for i in range(9):
                if board[i][j] == ".":
                    continue
                if board [i][j] not in seen:
                    seen.append(board[i][j])
                else:
                    return False
        for i in range(0,9,3):
            for j in range(0,9,3):
                seen = []
                for k in range(3):
                    for m in range(3):
                        if board[i+k][j+m] == ".":
                            continue
                        if board [i+k][j+m] not in seen:
                            seen.append(board[i+k][j+m])
                        else:
                            return False

        return True