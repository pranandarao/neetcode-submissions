class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = dict()
        for i in nums:
            d.setdefault(i, 0)
            d[i] += 1
        t = sorted(d.items(), key=lambda item: item[1], reverse=True)
        out = []
        for i in range(k):
            out.append(t[i][0])
        return out