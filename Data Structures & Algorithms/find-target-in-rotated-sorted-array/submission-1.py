class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # neetcode solution
        res = -1
        l = 0
        r = len(nums) - 1

        while l <= r:
            if nums[l] == target:
                res = l
                break
            # midpoint
            m = (l + r) // 2
            if nums[m] == target:
                res = m
            # left sorted portion
            if nums[l] <= nums[m]:
                # target is larger than mid value, so look more to the right for possible larger values
                # or if target is smaller than left value, look at the right portion for smaller values
                if target > nums[m] or target < nums[l]:
                    l = m + 1
                # target is less than mid value, but larger than left value
                # look in the left portion
                else:
                    r = m - 1
            # right sorted portion
            else:
                # if target smaller than mid value, then look more to the left
                # or if target greater than mid value AND right pointer, then look more to the left
                if target < nums[m] or target > nums[r]:
                    r = m - 1
                # target is greater than mid value, but less than right pointer, so look to the right
                else:
                    l = m + 1
                
        return res