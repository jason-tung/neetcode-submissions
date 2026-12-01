class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [(-math.inf, -1)]
        heights.append(0)
        m = 0
        for i in range(len(heights) + 1):
            h = heights[i] if i < len(heights) else 0
            while h < stack[-1][0]:
                poph, _ = stack.pop()
                prev_drop = stack[-1][1]
                m = max(m, (i - prev_drop - 1) * poph)
            stack.append((h, i))
        return m