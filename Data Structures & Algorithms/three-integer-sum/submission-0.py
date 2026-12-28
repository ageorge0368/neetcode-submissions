class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # neetcode solution
        nums.sort()  # sort the array
        return_list = []
        for i in range(len(nums)):
            # nums[i] + nums[j] + nums[k] = 0
            # nums[i] = -(nums[j] + nums[k])
            # -nums[i] = nums[j] + nums[k]
            # target = -nums[i]

            # Skip duplicate values for the first element
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            j = i + 1
            k = len(nums) - 1
            target = nums[i] * -1
            triplet = []
            while j < k:
                if (nums[j] + nums[k]) < target:  # increase the value of the sum
                    j += 1
                if (nums[j] + nums[k]) > target:  # decrease the value of the sum
                    k -= 1
                if (nums[j] + nums[k]) == target and j != k:
                    triplet = [nums[i], nums[j], nums[k]]
                    return_list.append(triplet)
                    j += 1
                    # Skip duplicate values for the second element
                    while j < k and nums[j] == nums[j - 1]:     # keep incrementing left pointer until its a different value
                        j += 1
            
        return return_list
