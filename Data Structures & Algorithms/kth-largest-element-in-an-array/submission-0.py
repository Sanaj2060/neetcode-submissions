import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # min heap by default
        heapq.heapify(nums)
        while(len(nums) > k):
            heapq.heappop(nums)
        return heapq.heappop(nums)