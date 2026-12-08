class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ctr = {}
        n, left, right = len(s), 0, 0
        res = 0
        while(right < n):
            curr_char = s[right]
            ctr[curr_char] = ctr.get(curr_char, 0) + 1
            if (right + 1 - left) - max(ctr.values()) > k:
                ctr[s[left]] -= 1
                left += 1
            res = max(res, right + 1 - left)
            right += 1
        return res