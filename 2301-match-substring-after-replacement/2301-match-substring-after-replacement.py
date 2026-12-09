class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        allowed: dict[str, set[str]] = defaultdict(set)
        for old_ch, new_ch in mappings:
            allowed[old_ch].add(new_ch)

        for start in range(n - m + 1):
            matched = True
            for offset in range(m):
                target_ch = s[start + offset]
                source_ch = sub[offset]
                if target_ch != source_ch and target_ch not in allowed[source_ch]:
                    matched = False
                    break
            if matched:
                return True

        return False