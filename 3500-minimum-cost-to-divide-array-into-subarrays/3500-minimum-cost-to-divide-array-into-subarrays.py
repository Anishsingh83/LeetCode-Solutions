class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # N[i] = sum(nums[:i]), S[i] = sum(cost[i:])
        N = [0, *accumulate(nums)]
        S = list(accumulate(cost[::-1]))[::-1]

        # hull entries: (x_start, slope_m, intercept_b)
        hull = []
        head = 0
        dp = 0

        for i in range(n):
            m = S[i]
            b = dp + (k - N[i]) * S[i]
            at = 0

            # Pop lines that become dominated before the new line overtakes them
            while hull:
                prev_x, prev_m, prev_b = hull[-1]
                # Ceiling intersection x where m * x + b <= prev_m * x + prev_b
                at = -((prev_b - b) // (prev_m - m))
                if at <= prev_x:
                    hull.pop()
                else:
                    break

            hull.append((at, m, b))

            # Advance head to the active lower-envelope line at x = N[i + 1]
            x = N[i + 1]
            while head + 1 < len(hull) and hull[head + 1][0] <= x:
                head += 1

            _, m, b = hull[head]
            dp = m * x + b

        return dp