class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        stack = [(-math.inf, -1)]
        heights.append(0)
        m = 0
        for i, h in enumerate(heights):
            while stack and h <= stack[-1][0]:
                poph, popi = stack.pop()
                prev_drop = stack[-1][1]
                m = max(m, (i - prev_drop - 1) * poph)
            stack.append((h, i))
        return m