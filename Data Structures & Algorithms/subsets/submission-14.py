class Solution:
    def iterative(self, nums: List[int]) -> List[List[int]]:
        # T: O(N * 2^N) | S: O(1)
        result = [[]]
        for num in nums:
            for i in range(len(result)):
                result.append(result[i] + [num])
        return result

    def recursive(self, nums: List[int]) -> List[List[int]]:
        # T: O(N * 2^N) | S: O(N)
        # N = Number of nums
        result, sub_result = [], []
        n = len(nums)
        def dfs(idx: int) -> None:
            if idx == n:
                result.append(sub_result.copy())
                return
            sub_result.append(nums[idx])
            dfs(idx + 1)
            sub_result.pop()
            dfs(idx + 1)
        dfs(0)
        return result

    def subsets(self, nums: List[int]) -> List[List[int]]:
        return self.iterative(nums)
        # return self.recursive(nums)
        