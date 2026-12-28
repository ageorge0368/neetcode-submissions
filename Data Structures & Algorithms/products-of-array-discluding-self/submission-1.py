class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # simpler solution, prefix * suffix prods will get current answer
        l_mult = 1
        r_mult = 1
        n = len(nums)
        prefix = [0] * n
        suffix = [0] * n

        for i in range(n):      # i will go forwards, j will go backwards
            j = n - 1 - i
            prefix[i] = l_mult  # will always update with prods BEFORE current index
            suffix[j] = r_mult  # will always update with prods AFTER current index

            l_mult *= nums[i]
            r_mult *= nums[j]

        result = []
        for i in range(n):
            result.append(prefix[i] * suffix[i])

        return result