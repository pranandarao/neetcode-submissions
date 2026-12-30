class Solution:
    def trap(self, height: List[int]) -> int:
        line = max(height)
        area = 0

        for i in range(line, 0, -1):
            t = 0
            inds = []
            for ind, j in enumerate(height):
                if j >= i:
                    inds.append(ind)
            if len(inds) <= 1:
                continue
            else:
                for i in range(0, len(inds) - 1):
                    area += inds[i + 1] - inds[i] - 1
        return area

