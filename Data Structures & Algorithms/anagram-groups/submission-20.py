class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicty = {}
        for i in range(len(strs)):
            sortedword = "".join(sorted(strs[i]))
            if sortedword in dicty:
                dicty[sortedword].append(strs[i])
            else:
                dicty[sortedword] = [strs[i]]
        
        return list(dicty.values())