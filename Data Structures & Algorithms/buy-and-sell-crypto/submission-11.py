class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # array prices 
        # prices[i] is price of NeetCoin on ith day
        # choose a single day to buy 1 neetcoin, different day to sell
        # return max profit achiavle
        # you can choose not to
        best = 0
        l = 0
        for r in range(len(prices)):
            while prices[l] > prices[r]:
                l += 1
            best = max(best, prices[r] - prices[l])
        return best
            
            
