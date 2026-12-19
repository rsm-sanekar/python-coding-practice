class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        total = 0
        for i in range(len(prices)-1):
            num1,num2 = prices[i], prices[i+1]
            if num2 > num1: 
                profit = num2 - num1
                total += profit
        return total 



