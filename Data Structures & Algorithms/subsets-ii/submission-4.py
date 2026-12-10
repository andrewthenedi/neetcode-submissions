class Solution:
    def iterative(self, nums: List[int]) -> List[List[int]]:
        # T: O(N * 2^N) | S: O(1)
        # N = Number of nums
        nums.sort()
        result = [[]]
        prev_end = 0
        for i, num in enumerate(nums):
            start = prev_end if i > 0 and num == nums[i - 1] else 0
            end = len(result)
            for j in range(start, end):
                result.append(result[j] + [num])
            prev_end = end
        return result

    def recursive(self, nums: List[int]) -> List[List[int]]:
        # T: O(N * 2^N) | S: O(N)
        # N = Number of nums
        nums.sort()
        result, sub_result = [], []
        n = len(nums)
        def dfs(idx: int) -> None:
            if idx == n:
                result.append(sub_result.copy())
                return
            sub_result.append(nums[idx])
            dfs(idx + 1)
            sub_result.pop()
            while idx < n - 1 and nums[idx] == nums[idx + 1]:
                idx += 1
            dfs(idx + 1)
        dfs(0)
        return result

    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        return self.iterative(nums)
        # return self.recursive(nums)
        