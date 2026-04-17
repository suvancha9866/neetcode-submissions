class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        toret = [1] * len(nums)
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i != j:
                    toret[i] *= nums[j]
        return toret
        