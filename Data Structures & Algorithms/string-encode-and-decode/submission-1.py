class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            cnt = len(s)
            encoded += f"{cnt}#{s}"
        return encoded

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            delimiter_idx = s.find('#', i)
            length = int(s[i:delimiter_idx])
            start = delimiter_idx + 1
            res.append(s[start:start + length])
            i = start + length
        return res