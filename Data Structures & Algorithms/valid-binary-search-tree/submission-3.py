# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # neetcode solution
            # pass in (-infinity, infinity) as initial interval!
        return self.valid(root, float("-inf"), float("inf"))

    def valid(self, node, left, right):
        if not node:        # an empty binary search tree is still a BST!
            return True
        
        # if node is either NOT smaller than right value or NOT larger than left value
        # return False for invalid BST
        if not (node.val < right and node.val > left): 
            return False
        
        # first one, check left subtree -> left value remains the same, right is update to curr val
            # closing in the interval from the right -> minimizing
        # second one, check right subtree -> left value updated to curr val, right remains the same
            # closing in the interval from the left -> maximizing
        return (self.valid(node.left, left, node.val) and self.valid(node.right, node.val, right))