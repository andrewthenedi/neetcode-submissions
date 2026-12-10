class Solution:
    def recursive(self, candidates: List[int], target: int) -> List[List[int]]:
        # T: O(T/M * 2^(T/M + N)) | S: O(T/M + N)
        # T = Value of target
        # M = Min of candidates
        # N = Number of candidates
        candidates.sort()
        result, sub_result = [], []
        n = len(candidates)
        def dfs(idx: int, remain: int) -> None:
            if remain == 0:
                result.append(sub_result.copy())
                return
            if idx == n:
                return
            if candidates[idx] <= remain:
                sub_result.append(candidates[idx])
                dfs(idx + 1, remain - candidates[idx])
                sub_result.pop()
            idx += 1
            while idx < n and candidates[idx] == candidates[idx - 1]:
                idx += 1
            dfs(idx, remain)
        dfs(0, target)
        return result

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        return self.recursive(candidates, target)
        