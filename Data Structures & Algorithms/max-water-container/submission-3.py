class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxi = 0
        for i in range(len(heights)):
            for j in range(i+1, len(heights)):
                maxi = max(min(heights[i], heights[j])*(j - i), maxi)
        return maxi
        