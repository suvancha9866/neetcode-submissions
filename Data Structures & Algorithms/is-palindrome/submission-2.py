class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        list_s = [letter for i,letter in enumerate(s) if letter.isalnum()]
        s = "".join(list_s)
        return s == s[::-1]
        