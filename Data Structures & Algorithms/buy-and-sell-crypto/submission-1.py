class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_prof = 0
        rest_sorted = sorted(prices[1:])
        for i in range(len(prices)):
            curr_num = prices[i]
            if len(rest_sorted) != 0:
                max_num_left = rest_sorted[len(rest_sorted) - 1]
                max_prof = max(max_prof, max_num_left - curr_num)
            if i != 0:
                rest_sorted.remove(prices[i])
        return max_prof

        