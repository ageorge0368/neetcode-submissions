# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # subRoot is only Null, which is always the child of a node with no children
        # also handles case when root is Null
            # if root is also Null, then they're the same, return True
            # if root is not Null, then there is a Null child in there somewhere, return True
        if not subRoot:
            return True
        # since after first check, subroot MUST exist
        # if root DNE but subroot does, then they don't match, so return False
        if not root:        
            return False

        # check if the subroot and where root is currently are the same
        if self.sameTree(root, subRoot):
            return True
        
        # if either the left or right sub tree has a match, then return True
        return (self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot))

    def sameTree(self, root1, root2):
        if not root1 and not root2:
            return True
        if not root1 or not root2:
            return False
        
        if root1.val != root2.val:
            return False
        
        return (self.sameTree(root1.left, root2.left) and self.sameTree(root1.right, root2.right))