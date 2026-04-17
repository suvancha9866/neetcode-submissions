class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dicty = {}
        for idex,num in enumerate(nums):
            if num not in dicty:
                dicty[num] = 1
            else:
                return True
        return False
        