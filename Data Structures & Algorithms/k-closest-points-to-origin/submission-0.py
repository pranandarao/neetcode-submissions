class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        minHeap = []

        for i in points:
            minHeap.append([i[0] ** 2 + i[1] ** 2, i])
        
        heapq.heapify(minHeap)

        out = []

        for _ in range(k):
            out.append(heapq.heappop(minHeap)[1])
        return out