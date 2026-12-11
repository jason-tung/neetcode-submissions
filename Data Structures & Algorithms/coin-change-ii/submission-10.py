class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [defaultdict(int) for _ in range(len(coins))]
        def sol(i, tot):
            if i == len(coins) or tot >= amount:
                return 1 if tot == amount else 0
            if tot not in dp[i]:
                dp[i][tot] = sol(i+1, tot) + sol(i, tot + coins[i])
            return dp[i][tot]
        return sol(0,0)