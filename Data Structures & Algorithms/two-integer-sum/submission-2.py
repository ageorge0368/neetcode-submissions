class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for i in range(len(nums)):
            hashMap[nums[i]] = i        # key: element, value: index
        
        for i in range(len(nums)):
            difference = target - nums[i] 
            j = hashMap.get(difference, 0)      # safer method of getting value from a key you don't know
            if i == j:
                continue
            else:  
                if difference in hashMap:       # if the difference value is in the hashmap
                    return [i, hashMap[difference]]     # return i and the index (value in hashmap) where the difference is in nums