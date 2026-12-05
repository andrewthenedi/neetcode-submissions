class Solution:
    def dfs(self, row: int, col: int, idx: int) -> bool:
        if idx >= len(self.word):
            return True
        if (row < 0 or col < 0 or row >= self.m or col >= self.n) or \
           ((row, col) in self.visited) or \
           (self.board[row][col] != self.word[idx]):
            return False
        self.visited.add((row, col))
        for d_row, d_col in self.directions:
            if self.dfs(row + d_row, col + d_col, idx + 1):
                return True
        self.visited.remove((row, col))
        return False

    def recursive(self, board: List[List[str]], word: str) -> bool:
        # T: O(M * N * 3^W) | S: O(W)
        # M = Number of rows
        # N = Number of cols
        # W = Length of word
        self.board = board
        self.word = word
        self.directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
        self.visited = set()
        self.m, self.n = len(self.board), len(self.board[0])
        for r in range(self.m):
            for c in range(self.n):
                if self.dfs(r, c, 0):
                    return True
        return False

    def exist(self, board: List[List[str]], word: str) -> bool:
        return self.recursive(board, word)
        