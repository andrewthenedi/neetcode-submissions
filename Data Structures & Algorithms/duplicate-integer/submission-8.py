class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # T: O(N) | S: O(1)
        # N = Number of nums
        found = set()
        for num in nums:
            if num in found:
                return True
            found.add(num)
        return False
