class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ctr = {}
        n, left, right = len(s), 0, 0
        maxL, res = 0, 0
        while(right < n):
            ctr[s[right]] = ctr.get(s[right], 0) + 1
            maxL = max(maxL, ctr[s[right]])
            while(right - left + 1 - maxL > k):
                ctr[s[left]] -= 1
                left += 1
            res = max(res, right - left + 1)
            right += 1
        return res