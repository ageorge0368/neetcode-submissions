class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # neetcode solution
        charSet = set()
        l = 0
        res = 0

        for r in range(len(s)): # will always iterate right pointer
            while s[r] in charSet:  # keep iterating left pointer to maintain a string that is all unique
                charSet.remove(s[l])    # remove the left pointer char that could be the duplicate
                l += 1      # iterate up
            charSet.add(s[r])       # add right pointer char to current substring
            length = r - l + 1         
            res = max(res, length)
        return res