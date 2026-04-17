class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        letters = set()
        lpoint = 0
        max_length = 0
        for i in range(len(s)):
            if s[i] in letters:
                while s[i] in letters:
                    letters.remove(s[lpoint])
                    lpoint += 1
                #max_length = max(i - lpoint + 1, max_length)
            letters.add(s[i])
            max_length = max(i - lpoint + 1, max_length)
        return max_length