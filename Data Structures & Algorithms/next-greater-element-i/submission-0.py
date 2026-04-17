class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        result = []
        for i in range(len(nums1)):
            index = nums2.index(nums1[i])
            result.append(-1)
            for j in range(index + 1, len(nums2)):
                if nums2[j] > nums1[i]:
                    result[i] = nums2[j]
                    break
        return result
        