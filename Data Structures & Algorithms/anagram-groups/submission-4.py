class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # simpler solution
        res = {}
        for s in strs:
            key = "".join(sorted(s))    # string of sorted characters of a string in strs
            if key not in res:
                res[key] = []
            res[key].append(s)
        
        return list(res.values())