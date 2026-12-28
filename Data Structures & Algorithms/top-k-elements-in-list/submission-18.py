class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # T: O(N) | S: O(N)
        # N = Number of nums
        counter_nums = {}
        max_count = 0
        for num in nums:
            if num not in counter_nums:
                counter_nums[num] = 1
            else:
                counter_nums[num] += 1
            max_count = max(max_count, counter_nums[num])
        bucket = [[] for _ in range(max_count)]
        for num, count in counter_nums.items():
            bucket[count - 1].append(num)
        top_k_freq = []
        for i in range(max_count - 1, -1, -1):
            if not bucket[i]:
                continue
            for num in bucket[i]:
                top_k_freq.append(num)
                k -= 1
                if not k:
                    return top_k_freq
         