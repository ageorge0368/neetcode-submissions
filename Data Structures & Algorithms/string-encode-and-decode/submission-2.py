class Solution:

    def encode(self, strs: List[str]) -> str:
        # encode with "[nums of string]#" starting each string
        result = ""
        for string in strs:
            length = len(string)
            result = result + str(length) + "#" + string
        
        print(result)
        return result

    def decode(self, s: str) -> List[str]:
        # better solution
        res = []
        while s:
            l, rem = s.split("#", 1)    # split string at the first instance of #
            length = int(l)             # "l" will have the length to read, so convert to int
            res.append(rem[:length])    # rem is remainder string, read the FIRST length characters
            s = rem[length:]            # make s now the string WITHOUT the FIRST length characters, and loop again
        return res
        