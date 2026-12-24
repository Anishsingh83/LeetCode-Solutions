class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        curr = 0
        total = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            curr += i - last[idx]
            last[idx] = i
            total += curr

        return total