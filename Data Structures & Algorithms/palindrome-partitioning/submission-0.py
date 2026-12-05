class Solution:
    def recursive(self, s: str) -> List[List[str]]:
        # T: O(N * 2^H) | O(H)
        # N = Length of s
        # H = Height of tree; O(LOG N) if balanced else O(N)
        result, sub_result = [], []
        n = len(s)
        def isPalindrome(left: int, right: int) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def dfs(idx: int) -> None:
            if idx == n:
                result.append(sub_result.copy())
                return
            for i in range(idx, n):
                if isPalindrome(idx, i):
                    sub_result.append(s[idx : i + 1])
                    dfs(i + 1)
                    sub_result.pop()
        dfs(0)
        return result

    def partition(self, s: str) -> List[List[str]]:
        return self.recursive(s)
        