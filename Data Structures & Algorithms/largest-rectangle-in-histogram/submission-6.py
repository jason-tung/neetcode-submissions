class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        smallest = []
        left_drop = [0] * len(heights)
        right_drop = [0] * len(heights)
        m = 0
        for i in range(len(heights)):
            h = heights[i]
            while smallest and smallest[-1][0] >= h:
                smallest.pop()
            left_drop[i] = smallest[-1][1] if smallest else -1
            smallest.append((h, i))
        smallest = []
        for i in range(len(heights) - 1,-1,-1):
            h = heights[i]
            while smallest and smallest[-1][0] >= h:
                smallest.pop()
            right_drop[i] = smallest[-1][1] if smallest else len(heights)
            smallest.append((h, i))
        for i,h in enumerate(heights):
            m = max(m, (right_drop[i] - left_drop[i] - 1) * h)
        return m
        
