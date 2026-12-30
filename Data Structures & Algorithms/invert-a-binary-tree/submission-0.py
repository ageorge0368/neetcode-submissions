# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        res = []

        self.inorderInvert(root, res)
        return root

    def inorderInvert(self, node, res):
        if not node:
            return []
        
        tmp = node.left
        node.left = node.right
        node.right = tmp

        self.inorderInvert(node.left, res)   # visit left
        res.append(node.val)    # visit current
        self.inorderInvert(node.right, res)  # visit right