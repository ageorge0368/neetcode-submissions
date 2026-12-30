# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return

        tmp = root.left         # current node operation (pre-order)
        root.left = root.right
        root.right = tmp

        self.invertTree(root.left)   # visit left
        self.invertTree(root.right)  # visit right
        
        return root
