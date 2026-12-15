class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ctr = Counter(nums)
        t = []
        for x,y in ctr.items():
            t.append((-1 * y,x))
        heapq.heapify(t)
        res = [heapq.heappop(t)[1] for _ in range(k)]
        return res