class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}
        def sol(i, holding):
            if i >= len(prices):
                return 0
            if (i, holding) not in dp:
                if holding:
                    dp[(i, True)] = max(sol(i+1, True), prices[i] + sol(i + 2, False))
                else:
                    dp[(i, False)] = max(sol(i+1, False), -prices[i] + sol(i+1, True))
            return dp[(i, holding)]
        return sol(0,False)