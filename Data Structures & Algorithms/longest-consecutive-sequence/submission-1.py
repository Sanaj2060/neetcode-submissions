class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uniq = set(nums)
        res = 0
        for n in uniq:
            c = n
            c_res = 0
            if (c - 1) not in uniq:
                c_res = 1
                while(c + 1 in uniq):
                    c_res += 1
                    c += 1
            res = max(res, c_res)
        return res