from heapq import heapify, heappop, heappush
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums1.extend(nums2)
        print(nums1)
        nums1.sort()
        print(nums1)
        # new_nums = []
        # for i in range(len(nums1) + len(nums2)):
        #     val = heappop(nums1)
        #     new_nums.append(val)
        #new_nums = list(new_nums)
        if len(nums1) % 2 == 0:
            return (nums1[int(len(nums1) / 2)] + nums1[int((len(nums1) / 2) -1)]) / 2
        else:
            return nums1[int((len(nums1) - 1) / 2)]
        