class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums) <= k:
            return list(set(nums))
        count = {}
        for num in nums:
            if num not in count:
                count[num] = 1
            else:
                count[num] = count[num] + 1
        max_count = max(count.values())
        print(max_count)
        max_num = 0
        return_list = []
        for i in range(k):
            for key in count.keys():
                if count[key] == max_count:
                    return_list.append(key)
                    max_num = key
                    break
            del count[max_num]
            if len(count) != 0:
                max_count = max(count.values())
        return return_list
        
            
        