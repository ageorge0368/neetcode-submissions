class Solution:
    def findMin(self, nums: List[int]) -> int:
        # rotates from left to right (->)
        # neetcode solution
        res = nums[0]
        l = 0
        r = len(nums) - 1

        while l <= r:   # valid left and right indices for searching
            # ascending order from left pointer to right, take min which is in left pointer
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break   # break out of loop, you're done now!
            
            # binary search algo now
            # midpoint in array
            m = (l + r) // 2
            res = min(res, nums[m])
            # if midpoint value is larger than left value, then look at right half of the array 
            # (which will have smaller values than from left to midpoint!)
            if nums[m] >= nums[l]:
                l = m + 1
            # else, move right pointer closer to the left to get smaller values! 
            # (from right to midpoint)
            else: 
                r = m - 1
        
        return res