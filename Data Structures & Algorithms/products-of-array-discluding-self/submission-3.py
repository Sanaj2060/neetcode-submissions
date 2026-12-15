class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1,2,4,6]

        # [1, 1, 2, 8]
        # [1, 6, 24, 48]
        n = len(nums)
        suffix = [1] * n
        preffix = [1] * n
        for i in range(len(nums)):
            if i == 0:
                continue
            p = nums[i - 1] * preffix[i - 1]
            preffix[i] = p
            s = nums[n - i] * suffix[i - 1]
            suffix[i] = s
        res = []
        for (x,y) in zip(preffix, suffix[::-1]):
            res.append(x * y)
        return res
            