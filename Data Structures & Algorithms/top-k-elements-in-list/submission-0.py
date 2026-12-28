class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # neetcode solution, bucket sort
        count = {}  # hashmap for counts of each number in nums
        
        # index -> count/freq of a number, element -> list of numbers that match that count
            # empty list for len(nums) + 1
        freq = [[] for i in range(len(nums) + 1)]
        # fre2 = [[]] * (len(nums) + 1)   # DON'T do this! will create the same referenced list n times!

        for n in nums:  # counting frequency of each num in nums, key: num, value: frequency
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():  # .items() returns each key, value pair in a dict
            freq[c].append(n)       # index will be the count, element will be the integer that has that count
        res = []
        for i in range(len(freq) - 1, 0, -1):   # from last index till index 0, decrementing by 1
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res