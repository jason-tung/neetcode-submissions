class Solution:
    def trap(self, height: List[int]) -> int:
        l,r = 0, len(height) - 1
        lw = rw = tot = 0
        while l <= r:
            if height[l] < height[r]:
                tot += max(0, min(lw, height[r]) - height[l])
                lw = max(lw, height[l])
                l += 1
            else:
                tot += max(0, min(rw, height[l]) - height[r])
                rw = max(rw, height[r])
                r -= 1
        return tot