class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        window = deque()
        res = []
        for i, n in enumerate(nums):
            while window and nums[window[-1]] <= n:
                window.pop()
            window.append(i)
            if window[0] <= i - k:
                window.popleft()
            if i >= k - 1:
                res.append(nums[window[0]])
        return res