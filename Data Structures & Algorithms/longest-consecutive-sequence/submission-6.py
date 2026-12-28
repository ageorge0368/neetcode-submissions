class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # neetcode solution
        numSet = set(nums)
        longest = 0

        for n in numSet:
            # check if its the start of a sequence -> num - 1 doesnt exist in set of values
            if (n-1) not in numSet: 
                length = 0
                while (n + length) in numSet:   # iterating length while the next consecutive num exist
                    length += 1
                longest = max(length, longest)  # once done, then compare with previous max longest seq.
        return longest
