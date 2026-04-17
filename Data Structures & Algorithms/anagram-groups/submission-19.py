class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = {}
        for string in strs:
            sorted_word = ''.join(sorted(string))
            if sorted_word in words:
                words[sorted_word].append(string)
            else:
                words[sorted_word] = [string]
        return list(words.values())
            


        