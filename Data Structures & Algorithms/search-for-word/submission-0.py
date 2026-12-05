class Solution:
    def dfs(self, row: int, col: int, idx: int, visited: Set[Tuple[int, int]]) -> bool:
        if idx >= len(self.word):
            return True
        if (row < 0 or col < 0 or row >= self.m or col >= self.n) or \
           ((row, col) in visited) or \
           (self.board[row][col] != self.word[idx]):
            return False
        visited.add((row, col))
        for d_row, d_col in self.directions:
            if self.dfs(row + d_row, col + d_col, idx + 1, visited):
                return True
        visited.remove((row, col))
        return False

    def recursive(self, board: List[List[str]], word: str) -> bool:
        self.board = board
        self.word = word
        self.directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
        self.m, self.n = len(self.board), len(self.board[0])
        for r in range(self.m):
            for c in range(self.n):
                if self.dfs(r, c, 0, set()):
                    return True
        return False

    def exist(self, board: List[List[str]], word: str) -> bool:
        return self.recursive(board, word)
        