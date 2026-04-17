class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        toret = [1] * len(nums)
        prefix = 1
        for i, num in enumerate(nums):
            toret[i] *= prefix
            prefix *= num
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            toret[i] *= postfix
            postfix *= nums[i]
        return toret


        