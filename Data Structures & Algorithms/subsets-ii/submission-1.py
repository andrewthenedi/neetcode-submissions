class Solution:
    def iterative(self, nums: List[int]) -> List[List[int]]:
        # T: O(2^N * N) | S: O(1)
        # N = Number of nums
        nums.sort()
        result = [[]]
        prev_idx = 0
        for i in range(len(nums)):
            idx = prev_idx if i > 0 and nums[i] == nums[i - 1] else 0
            prev_idx = len(result)
            for j in range(idx, prev_idx):
                subset = result[j].copy()
                subset.append(nums[i])
                result.append(subset)
        return result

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
        return self.iterative(nums)
        # return self.recursive(nums)
        