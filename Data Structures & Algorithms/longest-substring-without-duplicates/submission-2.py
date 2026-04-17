class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        length = 0
        max_length = 0
        counter = 1
        index = 0
        while index < len(s):
            if s[index] in window:
                #print(i, s[index])
                max_length = max(length, max_length)
                window = set()
                length = 1
                index = counter
                counter += 1
                window.add(s[index])
            else:
                length += 1
                window.add(s[index])
            index += 1
        max_length = max(length, max_length)
        return max_length
        