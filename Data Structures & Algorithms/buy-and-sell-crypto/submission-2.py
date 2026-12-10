class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_price=0
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
               price=prices[j]-prices[i]
               max_price=max(max_price,price)
        return max_price