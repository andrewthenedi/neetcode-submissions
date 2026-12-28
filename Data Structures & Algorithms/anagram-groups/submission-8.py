class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # T: O(M * N) | S: O(M)
        # M = Number of strs
        # N = Length of longest str
        ord_to_anagram = {}
        for s in strs:
            ord_s = [0] * 26
            for c in s:
                ord_s[ord(c) - ord('a')] += 1
            if tuple(ord_s) in ord_to_anagram:
                ord_to_anagram[tuple(ord_s)].append(s)
            else:
                ord_to_anagram[tuple(ord_s)] = [s]
        return list(ord_to_anagram.values())
