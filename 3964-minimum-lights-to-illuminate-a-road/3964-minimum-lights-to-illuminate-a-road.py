class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        cur = 0
        extra_end = -1

        for i in range(n):
            cur += diff[i]
            if cur > 0 or i <= extra_end:
                continue
            # Place additional bulb at min(n - 1, i + 1), covering up to min(n - 1, i + 2)
            ans += 1
            extra_end = min(n - 1, i + 2)

        return ans