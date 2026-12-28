class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # neetcode solution
            # using defaultdict(list) so code will default to [] for elements where count does not exist yet
        res = defaultdict(list)    # mapping charCount array (key) to all strings that match it (values)
        for string in strs:
            counts = [0] * 26
            for char in string:
                counts[ord(char) - ord("a")] += 1   # placing letter to correct index in counts by subtracting lowercase characters by their ASCII value
            
            # arrays can't be keys, so make it immutable with a tuple; append string to res dict to make lists of strings that match the count array frequency
            res[tuple(counts)].append(string)

        return list(res.values())
            
        
        
