class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict1 = {}
        dict2 = {}
        for idx,num in enumerate(s):
            if num in dict1:
                dict1[num] = dict1[num] + 1
            else:
                dict1[num] = 1
        for idx,num in enumerate(t):
            if num in dict2:
                dict2[num] = dict2[num] + 1
            else:
                dict2[num] = 1
        return dict1 == dict2
        