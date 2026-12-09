class Solution:
    def recursive(self, nums: List[int], target: int) -> List[List[int]]:
        # T: O(T/M * 2^(T/M + N)) | S: O(T/M + N)
        # T = Value of target
        # M = Min of nums
        # N = Number of nums
        result, sub_result = [], []
        def dfs(idx: int, remain: int) -> None:
            if remain == 0:
                result.append(sub_result.copy())
                return
            if idx == len(nums):
                return
            if remain >= nums[idx]:
                sub_result.append(nums[idx])
                dfs(idx, remain - nums[idx])
                sub_result.pop()
            dfs(idx + 1, remain)
        dfs(0, target)
        return result

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        return self.recursive(nums, target)
        