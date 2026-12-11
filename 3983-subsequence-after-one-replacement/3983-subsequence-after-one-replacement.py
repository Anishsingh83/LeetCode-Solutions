class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # 1. Check if s is already a subsequence without replacing anything
        j = 0
        for ch in t:
            if j < n and s[j] == ch:
                j += 1
        if j == n:
            return True

        INF = m + 1

        # 2. left[i]: earliest index in t where a wildcard/replacement for s[i] can sit
        #    after greedily matching s[0..i-1]
        left = [INF] * n
        p = 0
        for i in range(n):
            left[i] = p
            while p < m and t[p] != s[i]:
                p += 1
            if p < m:
                p += 1
            else:
                p = INF

        # 3. right[i]: latest index in t where a wildcard/replacement for s[i] can sit
        #    before greedily matching s[i+1..n-1] from the right
        right = [-1] * n
        p = m - 1
        for i in range(n - 1, -1, -1):
            right[i] = p
            while p >= 0 and t[p] != s[i]:
                p -= 1
            if p >= 0:
                p -= 1
            else:
                p = -1

        # 4. If for any i there exists an index k in t with left[i] <= k <= right[i],
        #    replacing s[i] with t[k] makes s a subsequence of t
        return any(left[i] <= right[i] for i in range(n))