class Solution:

    def encode(self, strs: List[str]) -> str:
        whole = ""
        for string in strs:
            whole += string + "|"
        return whole



    def decode(self, s: str) -> List[str]:
        return s.split("|")[:-1]
