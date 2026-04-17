class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_prof = 0
        for i in range(len(prices)):
            curr_num = prices[i]
            rest_sorted = sorted(prices[i+1:])
            print(prices)
            print(rest_sorted)
            if len(rest_sorted) != 0:
                max_num_left = rest_sorted[len(rest_sorted) - 1]
                max_prof = max(max_prof, max_num_left - curr_num)
        return max_prof

        