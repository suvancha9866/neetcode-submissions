class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for i in range(len(nums)):
            if nums[i] in counts:
                counts[nums[i]] += 1
            else:
                counts[nums[i]] = 1

        numbers = list(counts.keys())
        count = list(counts.values())
        topk = []
        for i in range(k):
            maximum = count.index(max(count))
            topk.append(numbers[maximum])
            numbers.pop(maximum)
            count.remove(max(count))
        return topk

        