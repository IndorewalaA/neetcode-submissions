class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # array prices 
        # prices[i] is price of NeetCoin on ith day
        # choose a single day to buy 1 neetcoin, different day to sell
        # return max profit achiavle
        # you can choose not to
        max_profit = 0
        l, r = 0, 0
        max_profit = 0
        while r < len(prices):
            if prices[r] < prices[l]:
                l = r
            if max_profit < prices[r] - prices[l]:
                max_profit = prices[r] - prices[l]
            r += 1
        return max_profit
            
