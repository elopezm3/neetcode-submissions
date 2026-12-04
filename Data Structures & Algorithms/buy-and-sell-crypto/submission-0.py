class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for i, price1 in enumerate(prices):
            for j in range(i+1, len(prices)):
                profit = prices[j] - price1
                if profit > max_profit:
                    max_profit = profit
        return max_profit