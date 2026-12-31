class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # neetcode solution
        res = []

        # i -> pointer to show which nums after we can still use
        # cur -> list that shows which elements we added to current list
        # total -> to keep track of elements in cur, if less still need to find target, if over then target can't be found, if target, target found
        def dfs(i, cur, total):
            if total == target:
                # appending viable copy of cur where the total is met, since cur will always change when going through other branches of the decision tree
                res.append(cur.copy())
                return
            # if went through all candidates or total is over target, then return back
            if i >= len(nums) or total > target:
                return
            
            # include value in candidates[i]
            cur.append(nums[i])
            dfs(i, cur, total + nums[i])
            cur.pop()   # cleaned up before evaluating the second branch

            # branch where value in candidates[i] is NOT included
            dfs(i + 1, cur, total)

        # called when index = 0, cur is empty list, and total = 0
        dfs(0, [], 0)
        return res

