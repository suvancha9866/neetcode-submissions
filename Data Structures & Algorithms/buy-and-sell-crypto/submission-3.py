class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 1
        maximum = 0
        while right < len(prices):
            working = prices[right] - prices[left]
            if working > maximum:
                maximum = working
            if right + 1 == len(prices):
                left += 1
                right = left +1
            else:
                right += 1
        return maximum