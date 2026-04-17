class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        sets1 = set(s1)
        for i in range(len(s2) - len(s1) + 1):
            if sorted(s2[i: i+len(s1)]) == sorted(s1) and sets1 == set(s2[i: i+len(s1)]):
                return True
        return False