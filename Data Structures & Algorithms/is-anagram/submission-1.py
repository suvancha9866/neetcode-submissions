class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word1 = {}
        word2 = {}
        if len(s) != len(t):
            return False
        for i in range(min(len(s), len(t))):
            if s[i] not in word1:
                word1[s[i]] = 1
            else:
                word1[s[i]] = word1[s[i]] + 1
            if t[i] not in word2:
                word2[t[i]] = 1
            else:
                word2[t[i]] = word2[t[i]] + 1
        return word1 == word2

        