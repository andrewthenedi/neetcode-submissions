class Solution:
    def recursive(self, n: int) -> List[str]:
        # T: O(N * 4^N / √N) | S: O(N)
        # N = Value of n
        result, sub_result = [], []
        def dfs(idx_open: int, idx_close: int) -> None:
            if idx_open == idx_close == n:
                result.append("".join(sub_result))
                return
            if idx_open < n:
                sub_result.append("(")
                dfs(idx_open + 1, idx_close)
                sub_result.pop()
            if idx_close < idx_open:
                sub_result.append(")")
                dfs(idx_open, idx_close + 1)
                sub_result.pop()
        dfs(0, 0)
        return result

    def generateParenthesis(self, n: int) -> List[str]:
        return self.recursive(n)
        