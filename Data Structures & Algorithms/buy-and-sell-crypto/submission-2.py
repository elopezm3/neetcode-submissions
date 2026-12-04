class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_number = prices[0]
        for i, price in enumerate(prices):
            if price < min_number:
                min_number = price
            profit = price - min_number
            if profit > max_profit:
                max_profit = profit
        return max_profit