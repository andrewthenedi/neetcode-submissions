class Solution:
    def iterative(self, nums: List[int]) -> List[List[int]]:
        # T: O(N * 2 ^ N) | S: O(1)
        # N = Number of nums
        result = [[]]
        for num in nums:
            result += [prefix + [num] for prefix in result]
        return result

    def dfs(self, idx: int) -> None:
        if idx == self.n:
            self.result.append(self.sub_result.copy())
            return
        self.sub_result.append(self.nums[idx])
        self.dfs(idx + 1)
        self.sub_result.pop()
        self.dfs(idx + 1)

    def recursive(self, nums: List[int]) -> List[List[int]]:
        # T: O(N * 2 ^ N) | S: O(N)
        # N = Number of nums
        self.result, self.sub_result = [], []
        self.nums = nums
        self.n = len(nums)
        self.dfs(0)
        return self.result

    def subsets(self, nums: List[int]) -> List[List[int]]:
        return self.iterative(nums)
        # return self.recursive(nums)
        