class Solution:
    def isPalindrome(self, s: str) -> bool:
        snew = "".join(s.lower().split(" ")) #may not be in place
        palin = ""
        for i in snew:
            if i.isalnum():
                palin += i
        return palin == palin[::-1]

