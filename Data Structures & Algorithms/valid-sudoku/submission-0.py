class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check cols
        # (0-8, 0-0), (0-8, 1-1), (0-8, 2-2)....
        # check rows
        # (0-0, 0-8), (1-1, 0-8), (2-2, 0-8)....
        # check grid
        # (0-2, 0-2), (0-2, 3-5), (0-2, 6-8)
        # (3-5, 0-2), (3-5, 3-5), (3-5, 6-8)
        # (6-8, 0-2), (6-8, 3-5), (6-8, 6-8)
        def checker(r_range, c_range):
            all_elem = []
            for r in range(r_range[0], r_range[1] + 1):
                for c in range(c_range[0], c_range[1] + 1):
                    if board[r][c] != '.':
                        all_elem.append(board[r][c])
            return len(all_elem) == len(set(all_elem))
        
        # check row and col
        for x in range(0,9):
            valid_row = checker((x,x), (0,8))
            valid_col = checker((0,8), (x,x))
            if not valid_row or not valid_col:
                return False

        pairs = [(0,2), (3,5), (6,8)]
        for x in pairs:
            for y in pairs:
                # print(x,y)
                valid_grid = checker(x, y)
                # print(valid_grid)
                if not valid_grid:
                    return False
        return True
        