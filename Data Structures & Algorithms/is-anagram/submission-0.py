class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_dict = {}
        t_dict = {}
        for char in s:
            s_dict[char] = s_dict.get(char, 0) + 1  # getting counts for each character in the string!
        for char in t:
            t_dict[char] = t_dict.get(char, 0) + 1  # getting counts for each character in the string!

        sorted_s = dict(sorted(s_dict.items()))
        sorted_t = dict(sorted(t_dict.items()))

        for i in s:
            if i in sorted_s and i in sorted_t:
                if sorted_s[i] != sorted_t[i]:
                    return False
            else:
                return False
        
        return True