class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        res = 0
        b = float('inf')
        p = 0
        for i in range(len(prices)):
            b = min(prices[i],b)
            if b <= prices[i]:
                p = prices[i] - b
                res = max(res,p)

        return res 
        