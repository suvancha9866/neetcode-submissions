class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        pointerl = 0
        pointerh = len(heights) - 1
        while pointerl < pointerh:
            while pointerl < pointerh:
                temp = min(heights[pointerl], heights[pointerh]) * (pointerh - pointerl)
                print(temp)
                if temp > max_area:
                    max_area = temp
                pointerl += 1
            pointerh -= 1
            pointerl = 0
        return max_area
        