class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_cnt, t_cnt = Counter(s), Counter(t)
        if len(s_cnt) != len(t_cnt):
            return False
        for k,v in s_cnt.items():
            if k in t_cnt and t_cnt[k] == v:
                continue
            else:
                return False
        return True