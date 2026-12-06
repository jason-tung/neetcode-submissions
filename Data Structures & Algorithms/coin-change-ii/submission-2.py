class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = defaultdict(int)
        def sol(i, tot):
            if tot > amount:
                return 0
            if i == len(coins):
                return 1 if amount == tot else 0
            if (i, tot) not in dp:
                dp[(i, tot)] = sol(i, tot + coins[i]) + sol(i + 1, tot)
            return dp[(i, tot)]
        return sol(0, 0)