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
        return_list = []
        i = 0
        while i < len(s):
            # first char is always a number
            j = i
            # get reading length
            while s[j] != "#":
                j +=1
            read_length = int(s[i:j])   # j in this case will be "#"

            string = ""
            k = 0
            while k < read_length:
                string += s[j+k+1]
                k+=1
            return_list.append(string)

            i = j + k + 1
        
        return return_list
