class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = [intervals[0]]
        for i in intervals[1:]:
            x, y = i[0], i[1]
            if res[-1][1] >= x:
                res[-1][1] = max(y, res[-1][1])
            else:
                res.append([x,y])
        return res

        