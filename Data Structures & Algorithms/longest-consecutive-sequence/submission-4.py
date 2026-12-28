class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = set(nums)

        if not set_nums:
            return 0

        n = len(nums)
        longest = 1

        for num in set_nums:
            if (num - 1) not in set_nums:
                lookup = num + 1
                count = 1
                while lookup in set_nums:
                    count += 1
                    lookup = lookup + 1
                longest = max(longest, count)

        return longest