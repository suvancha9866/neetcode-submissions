class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        for i in range(len(temperatures)):
            pointer = i
            while pointer < len(temperatures) and temperatures[i] >= temperatures[pointer]:
                pointer +=1
            if pointer == len(temperatures):
                continue
            result[i] = pointer - i
        return result