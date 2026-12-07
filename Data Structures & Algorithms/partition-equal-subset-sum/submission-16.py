class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        target = sum(nums)
        if target%2:
            return False
        target//=2
        dp = defaultdict(bool)
        dp[target] = True
        for i in range(n - 1, -1, -1):
            nxt = dp.copy()
            for k in dp:
                t = k - nums[i]
                if t >= 0:
                    nxt[t] = True
            dp = nxt
        return dp[0]