class Solution:
    def recursive(self, nums: List[int]) -> List[List[int]]:
        # T: O(N! * N) | S: O(N)
        # N = Number of nums
        result = []
        n = len(nums)
        def dfs(idx: int):
            if idx == n:
                result.append(nums.copy())
                return
            for i in range(idx, n):
                nums[i], nums[idx] = nums[idx], nums[i]
                dfs(idx + 1)
                nums[i], nums[idx] = nums[idx], nums[i]
        dfs(0)
        return result

    def permute(self, nums: List[int]) -> List[List[int]]:
        return self.recursive(nums)
        