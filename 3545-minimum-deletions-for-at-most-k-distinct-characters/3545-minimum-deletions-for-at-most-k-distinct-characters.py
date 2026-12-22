class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())
        excess = len(counts) - k
        if excess <= 0:
            return 0
        return sum(counts[:excess])        