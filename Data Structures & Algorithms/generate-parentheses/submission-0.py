class Solution:
    def recursive(self, n: int) -> List[str]:
        # T: O(4^N / √N) | S: O(N)
        # N = Value of n
        result, sub_result = [], []
        def dfs(count_open: int, count_close: int) -> None:
            if count_open == count_close == n:
                result.append("".join(sub_result))
                return
            if count_open < n:
                sub_result.append("(")
                dfs(count_open + 1, count_close)
                sub_result.pop()
            if count_close < count_open:
                sub_result.append(")")
                dfs(count_open, count_close + 1)
                sub_result.pop()
        dfs(0, 0)
        return result

    def generateParenthesis(self, n: int) -> List[str]:
        return self.recursive(n)
        