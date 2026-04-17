class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        keynums = []
        valnums = []
        listy = []
        for idx,num in enumerate(nums):
            if num in keynums:
                index = keynums.index(num)
                valnums[index] = valnums[index] + 1
            else:
                keynums.append(num)
                valnums.append(1)
        while k > 0:
            index = valnums.index(max(valnums))
            valnums.pop(index)
            toret = keynums[index]
            keynums.pop(index)
            listy.append(toret)
            k -= 1
        return listy

        