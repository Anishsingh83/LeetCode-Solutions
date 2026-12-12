class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        M = 10**5
        first_max = 0
        second_max = 0
        for x in nums:
            ax = abs(x)
            if ax >= first_max:
                second_max = first_max
                first_max = ax
            elif ax > second_max:
                second_max = ax
        return first_max * second_max * M