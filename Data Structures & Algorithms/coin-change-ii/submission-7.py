class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = defaultdict(int)
        dp[0] = 1
        for c in coins:
            for tot in range(1, amount + 1):
                dp[tot] += dp[tot - c]
        return dp[amount]