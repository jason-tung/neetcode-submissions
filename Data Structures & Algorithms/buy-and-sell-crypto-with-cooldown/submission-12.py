class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        prev_holding = prev_sold = prev2_sold = 0
        for i in range(len(prices) - 1, -1, -1):
            next_sold = max(prev_sold, -prices[i] + prev_holding)
            next_holding = max(prev_holding, prices[i] + prev2_sold)
            prev_sold, prev_holding, prev2_sold = next_sold, next_holding, prev_sold 
        return prev_sold