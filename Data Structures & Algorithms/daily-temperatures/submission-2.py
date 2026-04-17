class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        l = 0
        r = 1
        toret = [0] * len(temperatures)
        while l < len(temperatures) - 1:
            if temperatures[l] < temperatures[r]:
                toret[l] = r - l
                l += 1
                r = l + 1
            else:
                r += 1
            if r == len(temperatures):
                l+=1
                r = l + 1
        return toret
        