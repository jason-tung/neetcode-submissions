class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = defaultdict(int)
        dp[amount] = 1
        for c in coins:
            for amnt in range(amount, -1, -1):
                dp[amnt] += dp[amnt + c]
        return dp[0]