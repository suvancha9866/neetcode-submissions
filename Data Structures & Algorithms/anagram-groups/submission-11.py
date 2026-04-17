class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = {}
        for string in strs:
            char_list = [letter for letter in string]
            char_list.sort()
            char_tuple = tuple(char_list)
            if char_tuple in words:
                words[char_tuple].append(string)
            else:
                words[char_tuple] = [string]
        return list(words.values())
            


        