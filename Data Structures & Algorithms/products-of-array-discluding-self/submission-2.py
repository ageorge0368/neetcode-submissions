class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # better solution
        n = len(nums)
        result = [1] * n
        pre = 1

        for i in range(n):
            result[i] = pre         # will only be updated with prods from elements BEFORE current index
            pre = pre * nums[i]

        post = 1
        for i in reversed(range(n)):  
            result[i] = post * result[i]    # will only be updated with prods from elements AFTER current index
            post = post * nums[i]

        return result   