# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # neetcode solution 3
            # iterative DFS -> emulating the call stack
        if not root:
            return 0

        stack = [[root, 1]]
        res = 1
        while stack:        # while there's nodes to check
            # will pop Null nodes too, but will not be processed due to if statement
            node, depth = stack.pop()

            if node:        # only processing nodes that are not Null
                res = max(res, depth)       # preorder DFS -> root, left, right
                stack.append([node.left, depth + 1])    # you could add a Null val if no children
                stack.append([node.right, depth + 1])
        
        return res