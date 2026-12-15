class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        w_z, wo_z = 0, 1
        for n in nums:
            if n != 0:
                wo_z *= n
            else:
                w_z += 1
        if w_z > 1:
            return [0] * len(nums)
        p = 0 if w_z > 0 else wo_z
        res = []
        for n in nums:
            if n != 0:
                res.append(p//n)
            else:
                res.append(wo_z)
        return res