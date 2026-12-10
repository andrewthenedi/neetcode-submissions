class Solution:
    def recursive(self, nums: List[int]) -> List[List[int]]:
        # T: O(N * N!) | S: O(N)
        # N = Number of nums
        result = []
        n = len(nums)
        def dfs(idx: int) -> None:
            if idx == n:
                result.append(nums.copy())
                return
            for i in range(idx, n):
                nums[idx], nums[i] = nums[i], nums[idx]
                dfs(idx + 1)
                nums[idx], nums[i] = nums[i], nums[idx]
        dfs(0)
        return result

    def permute(self, nums: List[int]) -> List[List[int]]:
        return self.recursive(nums)
        