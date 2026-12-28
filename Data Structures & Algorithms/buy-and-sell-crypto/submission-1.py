class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # neetcode solution
        l = 0
        r = l + 1

        maxProfit = 0
        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                maxProfit = max(maxProfit, profit)
            else:
                l = r   # skipping all the way to the lower price, not just the price the next day
            r += 1
        
        return maxProfit
             