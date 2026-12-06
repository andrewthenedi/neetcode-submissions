class Solution:
    def iterative(self, digits: str) -> List[str]:
        # T: O(N * 4^N) | S: O(N * 4^N) auxiliary, excluding output
        # N = Number of digits
        if not digits:
            return []
        result = [""]
        for d in digits:
            result = [prefix + c for prefix in result for c in self.digit_to_chars[d]]
        return result

    def recursive(self, digits: str) -> List[str]:
        # T: O(N * 4^N) | S: O(N) auxiliary, excluding output
        # N = Number of digits
        result, sub_result = [], []
        def dfs(idx: int) -> None:
            if idx == len(digits):
                result.append("".join(sub_result))
                return
            if digits[idx] not in self.digit_to_chars:
                return
            for c in self.digit_to_chars[digits[idx]]:
                sub_result.append(c)
                dfs(idx + 1)
                sub_result.pop()
        if digits:
            dfs(0)
        return result

    def letterCombinations(self, digits: str) -> List[str]:
        self.digit_to_chars = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"]
        }
        # return self.iterative(digits)
        return self.recursive(digits)
        