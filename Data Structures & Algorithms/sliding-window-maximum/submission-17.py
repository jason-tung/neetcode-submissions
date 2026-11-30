class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        dq = deque()
        for i, n in enumerate(nums):
            while dq and n > nums[dq[-1]]:
                dq.pop()
            dq.append(i)
            while dq[0] < i - k + 1:
                dq.popleft()
            if i >= k- 1:
                res.append(nums[dq[0]])
        return res

            