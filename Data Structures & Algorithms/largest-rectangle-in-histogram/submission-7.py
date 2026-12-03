class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights.append(0)
        smallest = []
        m = 0
        for i in range(len(heights)):
            h = heights[i]
            while smallest and smallest[-1][0] >= h:
                ph,pi = smallest.pop()
                nxt_small_i = smallest[-1][1] if smallest else -1
                m = max(m, (i - nxt_small_i - 1) * ph)
            smallest.append((h, i))
        return m
        
