class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [[-math.inf] * 2 for _ in prices]
        def sol(i, can_buy):
            if i >= len(prices):
                return 0
            if dp[i][can_buy] == -math.inf:
                if can_buy:
                    dp[i][1] = max(sol(i+1, 0) - prices[i], sol(i+1, 1))
                else:
                    dp[i][0] = max(sol(i+2, 1) + prices[i], sol(i+1, 0))
            return dp[i][can_buy]
        return sol(0, 1)
                
        
                