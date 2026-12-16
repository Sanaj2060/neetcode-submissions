class Solution:
    def isValid(self, s: str) -> bool:
        p_map = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        stk = []
        for c in s:
            if c in p_map and stk:
                if stk.pop() != p_map[c]:
                    return False
            else:
                stk.append(c)
        return len(stk) == 0