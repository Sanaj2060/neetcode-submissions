class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        def backtrack(r, c, idx):
            if idx == len(word):
                return True
            elif r >= rows or r < 0 or c >= cols or c < 0 or board[r][c] != word[idx]:
                return False
            currChar = board[r][c]
            board[r][c] = '#'
            found = (
                backtrack(r, c + 1, idx + 1)
                or
                backtrack(r, c - 1, idx + 1)
                or
                backtrack(r + 1, c, idx + 1)
                or
                backtrack(r - 1, c, idx + 1)
            )
            board[r][c] = currChar
            return found
        
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word[0] and backtrack(i, j, 0):
                    return True
        return False
        