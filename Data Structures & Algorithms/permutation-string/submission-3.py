class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        sets1 = set(s1)
        #window length 3
        for i in range(0, len(s2) - len(s1) + 1):
            print(s2[i:i + len(s1)])
            if sets1 == set(s2[i:i + len(s1)]) and sorted(s2[i:i + len(s1)]) == sorted(s1):
                return True
        return False
        