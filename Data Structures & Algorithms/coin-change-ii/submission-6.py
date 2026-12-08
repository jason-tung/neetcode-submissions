class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[-1] * (amount + 1) for _ in coins]
        def sol(i, tot):
            if i >= len(coins) or tot >= amount:
                return int(tot == amount)
            if dp[i][tot] == -1:
                dp[i][tot] = sol(i, tot + coins[i]) + sol(i+1, tot)
            return dp[i][tot]
        return sol(0,0)