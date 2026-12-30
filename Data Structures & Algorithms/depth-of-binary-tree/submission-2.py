# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # neetcode solution 1
            # recursive DFS
        if not root:
            return 0

        # get the depth of the left subtree and right subtree, get their max
        # then add by 1 to account for the current node
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))