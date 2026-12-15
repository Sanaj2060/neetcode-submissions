class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # bucket sort
        # list of list
        n = len(nums)
        bucket = [[] for _ in range(n + 1)]
        ctr = Counter(nums)
        for num, c in ctr.items():
            bucket[c].append(num)
        res = []
        while(n >= 0 and len(res) < k):
            res.extend(bucket[n - 1])
            n -= 1
        return res