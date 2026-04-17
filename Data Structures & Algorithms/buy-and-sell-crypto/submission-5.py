class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximum = 0
        minimum = prices[0]
        for i in range(len(prices)):
            minimum = min(minimum, prices[i])
            maximum = max(prices[i] - minimum, maximum)
            
        return maximum