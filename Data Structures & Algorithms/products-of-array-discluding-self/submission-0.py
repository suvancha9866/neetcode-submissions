class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        return_list = []
        for i in range(len(nums)):
            whole = 1
            for j in range(len(nums)):
                if i != j:
                    whole *= nums[j]
            return_list.append(whole)
        return return_list


        