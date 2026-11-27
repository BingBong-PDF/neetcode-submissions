class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        l,r = 0,1
        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                best = max(profit, best)
            else:
                l=r
            r += 1
        return best


            