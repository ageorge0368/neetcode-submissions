class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # neetcode solution
        if t == "":
            return ""
        
        countT = {} # dictionary of counts for string t
        window = {} # dictionary of counts for window substring

        # getting count of chars in string t
        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        # number of char met for valid window substring (if equal to need, then its a valid substring)
        # meant to be a check if a substring is valid with string t
        have = 0
        need = len(countT)  # number of unique chars for valid substring
        res = [-1, -1]
        resLen = float("inf")
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)    # add count of c to window

            # only check with chars that are in string t, if the freq. of c in window 
            # is EXACTLY the same as the freq. in string t, then increment have
            if c in countT and window[c] == countT[c]:
                have += 1
            
            while have == need: # only shrinking the window while the substring inside is STILL valid
                # update our result
                if (r - l + 1) < resLen:    # found a smaller, STILL valid substring, update result
                    res = [l, r]
                    resLen = (r - l + 1)
                # pop from the left of our window -> shrink the window
                window[s[l]] -= 1

                # now the window is shrunk, if the string is NOT LONGER valid (window[s[l]] < countT[s[l]])
                # decrement have, since we're NOT meeting the need requirement!
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1  # removed one char from the left, so increment left pointer up
        
        l, r = res
        return s[l:r + 1] if resLen != float("inf") else ""
        