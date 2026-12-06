class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        max_profit = float("-inf")

        while i<len(prices)-1:
            j = i+1
            while j<len(prices):
                profit = prices[j]-prices[i]
                if profit>max_profit:
                    max_profit = profit
                
                j+=1

            i+=1

        return max(max_profit, 0)


        