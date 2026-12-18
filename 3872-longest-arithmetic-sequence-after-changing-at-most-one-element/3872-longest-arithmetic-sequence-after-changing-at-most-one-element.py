from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # Precompute left[i]: length of longest arithmetic subarray ending at i
        # Precompute right[i]: length of longest arithmetic subarray starting at i
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(max(left), max(right))

        # 1. Change an endpoint (0 or n-1) to extend by 1
        ans = max(ans, right[1] + 1, left[n - 2] + 1)

        # 2. Change an interior element nums[i]
        for i in range(1, n - 1):
            # Extend left or right run by 1
            ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)

            # Bridge i-1 and i+1 if (nums[i+1] - nums[i-1]) is even
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 == 0:
                d = diff // 2
                # Length of arithmetic subarray ending at i-1 with step d
                if i == 1:
                    l_len = 1
                elif nums[i - 1] - nums[i - 2] == d:
                    l_len = left[i - 1]
                else:
                    l_len = 2

                # Length of arithmetic subarray starting at i+1 with step d
                if i + 2 == n:
                    r_len = 1
                elif nums[i + 2] - nums[i + 1] == d:
                    r_len = right[i + 1]
                else:
                    r_len = 2

                # Check if the bridged segment actually has step d on both sides
                l_ok = (i == 1) or (nums[i - 1] - nums[i - 2] == d)
                r_ok = (i + 2 == n) or (nums[i + 2] - nums[i + 1] == d)
                if l_ok and r_ok:
                    ans = max(ans, l_len + 1 + r_len)
                elif l_ok:
                    ans = max(ans, l_len + 2)
                elif r_ok:
                    ans = max(ans, r_len + 2)
                else:
                    ans = max(ans, 3)

        return min(ans, n)