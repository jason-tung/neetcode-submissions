class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        target = sum(nums)
        if target%2:
            return False
        target//=2
        dp = defaultdict(bool)
        for i in range(n):
            nxt = dp.copy()
            for k in dp:
                t = k + nums[i]
                if t <= target:
                    nxt[k + nums[i]] = True
            nxt[nums[i]] = True
            dp = nxt
        return dp[target]