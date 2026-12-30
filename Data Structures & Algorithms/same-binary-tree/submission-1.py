# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # neetcode solution
        if not p and not q:     # if both nodes are Null, then return True
            return True
        if not p or not q:      # if either of the nodes are Null, then the other is not Null, so False
            return False
        
        if p.val != q.val:  # comparing values
            return False
        
        # if both the left subtree and the right subtree are the same, then it returns True
            # else, it returns False
        return (self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right))