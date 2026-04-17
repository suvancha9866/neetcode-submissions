class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        toret = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            toret[i] *= prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(len(nums)-1, -1, -1):
            toret[i] *= suffix
            suffix *= nums[i]
        return toret