class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights.append(0)
        m = 0
        stack = []
        for i,h in enumerate(heights):
            while stack and h <= heights[stack[-1]]:
                popped_height = heights[stack.pop()]
                left_drop = stack[-1] if stack else -1
                m = max(m, (i - left_drop - 1) * popped_height)
            stack.append(i)
        return m

            # 1 5 6 7 1
            # 0 1 2 3 4