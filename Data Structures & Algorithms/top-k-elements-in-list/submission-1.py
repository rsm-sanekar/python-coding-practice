class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s = {}
        for num in nums:
            s[num] = s.get(num,0) + 1
        
        heap = []
        for num, cnt in s.items():
            heapq.heappush(heap, (cnt,num))
            if len(heap) > k:
                heapq.heappop(heap)
        return [num for cnt, num in heap]