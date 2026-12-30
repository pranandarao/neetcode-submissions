class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        m = 0
        stack = []

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                t = stack.pop()
                m = max((i - t[0]) * t[1], m)
                start = t[0]
            stack.append([start, h])
        
        for i, h in stack:
            m = max(m, (len(heights) - i) * h)
        return m

