class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i in range(len(nums)):
            if nums[i] in count:
                count[nums[i]] =  count[nums[i]] + 1
            else:
                count[nums[i]] =  1

        reverse = []
        for key,val in count.items():
            reverse.append([val, key])
        
        reverse.sort(reverse = True)
        result = []
        for i in range(k):
            result.append(reverse[i][1])
        return result

        
            
        