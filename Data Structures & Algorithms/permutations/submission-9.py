class Solution:
    def recursive(self, nums: List[int]) -> List[List[int]]:
        # T: O(N * N!) | S: O(N)
        # N = Number of nums
        result, sub_result = [], []
        visited = set()
        def dfs() -> None:
            if len(sub_result) == len(nums):
                result.append(sub_result.copy())
                return
            for num in nums:
                if num in visited:
                    continue
                visited.add(num)
                sub_result.append(num)
                dfs()
                visited.remove(num)
                sub_result.pop()
        dfs()
        return result

    def permute(self, nums: List[int]) -> List[List[int]]:
        return self.recursive(nums)
        