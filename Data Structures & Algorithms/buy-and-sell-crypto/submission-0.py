class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        L = 0
        maxProfit = 0
        R = L + 1
        while R < len(prices):

            if prices[R] < prices[L]:
                L = R
            else:
                if prices[R] - prices[L] > maxProfit:
                    maxProfit = prices[R] - prices[L]
                R += 1
        return maxProfit

        


