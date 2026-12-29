class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # neetcode solution
        count = {}
        res = 0
        l = 0
        for r in range(len(s)):
            # getting the counts of each specific char as they're seen by r, lowest default becomes 1 for a new unique character
            count[s[r]] = 1 + count.get(s[r], 0)

            # max(count.values) is the most frequent char in the substring
            # length of substring - most frequent char in substring = # of replacements in substring
            # keep looping until the # of replacements is greater than allowed (k), to shift the left
                # pointer until its a valid substring
            while ((r - l + 1) - max(count.values())) > k:
                count[s[l]] -= 1    # decrement the value of that character from the dictionary of freqs.
                l += 1

            res = max(res, r - l + 1) # r-l+1 is the length of the possible substring after replacements
        return res
        
