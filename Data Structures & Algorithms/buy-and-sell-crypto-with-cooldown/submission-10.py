class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp_coin = dp_no_coin = dp_no_coin_twice = 0
        for i in range(len(prices) - 1, -1, -1):
            dp_coin_nxt = max(prices[i] + dp_no_coin_twice, dp_coin)
            dp_no_coin_nxt = max(-prices[i] + dp_coin, dp_no_coin)
            dp_coin, dp_no_coin, dp_no_coin_twice = dp_coin_nxt, dp_no_coin_nxt, dp_no_coin
        return dp_no_coin

                
        
        # 1 3 4 0 4 

        # sol_coin = prices[i] + no_coin_twice