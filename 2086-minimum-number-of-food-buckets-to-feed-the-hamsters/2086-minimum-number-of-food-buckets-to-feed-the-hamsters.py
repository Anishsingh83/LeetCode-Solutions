class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        placed = set()
        bucket = 0

        for i, ch in enumerate(hamsters):
            if ch != "H":
                continue

            if (i - 1) in placed:
                continue

            if i + 1 < n and hamsters[i + 1] == ".":
                placed.add(i + 1)
                bucket += 1

            elif i - 1 >= 0 and hamsters[i - 1] == ".":
                placed.add(i - 1)
                bucket += 1

            else:
                return -1
        return bucket                        