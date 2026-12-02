class Solution:
    def recursive(self, nums: List[int]) -> List[List[int]]:
        # T: O(2^N * N) | S: O(N)
        # N = Number of nums
        nums.sort()
        result = []
        subset = []
        n = len(nums)
        def dfs(idx: int):
            if idx == n:
                result.append(subset.copy())
                return
            subset.append(nums[idx])
            dfs(idx + 1)
            subset.pop()
            while idx < n - 1 and nums[idx] == nums[idx + 1]:
                idx += 1
            dfs(idx + 1)
        dfs(0)
        return result

    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        return self.recursive(nums)
        