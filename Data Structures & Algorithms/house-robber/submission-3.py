from functools import lru_cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        @lru_cache(None)
        def robbing(idx):
            if idx >= len(nums):
                return 0
            rob_curr = nums[idx] + robbing(idx + 2)
            skip_curr = robbing(idx + 1)
            return max(rob_curr, skip_curr)

        return robbing(0)