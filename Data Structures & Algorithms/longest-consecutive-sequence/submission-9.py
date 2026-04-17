class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        max_count = 1
        count = 1
        nums = sorted(list(set(sorted(nums))))
        print(nums)
        for i in range(0, len(nums) - 1):
            print(nums[i] + 1, nums[i+1])
            if nums[i] + 1 == nums[i+1]:
                count +=1
                print(nums[i] + 1, nums[i+1])
                #print(nums[i])
            else:
                print("cutoff", nums[i])
                #count +=1
                if count > max_count:
                    #print(count)
                    max_count = count
                count = 1
        if count > max_count:
            max_count = count
        return max_count

        