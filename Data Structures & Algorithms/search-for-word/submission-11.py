class Solution:
    def recursive(self, board: List[List[str]], word: str) -> bool:
        # T: O(M * N * 3^W) | S: O(W)
        # M = Number of rows
        # N = Number of cols
        # W = Number of word
        directions = {
            (0,1),
            (1,0),
            (0,-1),
            (-1,0)
        }
        visited = set()
        ROWS, COLS = len(board), len(board[0])
        def dfs(row: int, col: int, idx: int) -> bool:
            if idx == len(word):
                return True
            if row < 0 or row == ROWS or col < 0 or col == COLS or \
               board[row][col] != word[idx] or \
               (row, col) in visited:
                  return False
            visited.add((row, col))
            for dir_row, dir_col in directions:
                if dfs(row + dir_row, col + dir_col, idx + 1):
                    return True
            visited.remove((row, col))
            return False
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
        return False

    def exist(self, board: List[List[str]], word: str) -> bool:
        return self.recursive(board, word)