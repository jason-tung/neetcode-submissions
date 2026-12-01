class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        lshort = [math.inf] * n
        rshort = [math.inf] * n
        stack = []
        m = 0
        for i, h in enumerate(heights):
            while stack and h <= heights[stack[-1]]:
                stack.pop()
            lshort[i] = stack[-1] if stack else -1
            stack.append(i)
        stack = []
        for i in range(n - 1, -1, -1):
            h = heights[i]
            while stack and h <= heights[stack[-1]]:
                stack.pop()
            rshort[i] = stack[-1] if stack else n
            stack.append(i)
        for i in range(n):
            m = max(m, ((rshort[i] - 1) - (lshort[i] + 1) + 1) * heights[i])
        return m