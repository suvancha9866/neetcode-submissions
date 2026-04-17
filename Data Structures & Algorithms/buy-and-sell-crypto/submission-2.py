class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprof = 0
        minbuy = prices[0]
        for i in prices:
            maxprof = max(maxprof, i - minbuy)
            minbuy = min(minbuy, i)
        return maxprof