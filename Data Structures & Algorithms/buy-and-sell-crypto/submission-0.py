class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0
        for index, price in enumerate(prices):
            future_prices = prices[index + 1:]
            if future_prices:
                maximum_selling_price = max(future_prices)
                profit = maximum_selling_price - price
                if profit > max_profit:
                    max_profit = profit

        return max_profit        

        