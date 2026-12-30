# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # neetcode solution
        curr = root

        while curr:     # will run forever since we will eventually find a solution
            # if both p and q are larger than current node, then go to right subtree
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right
            # if both p and q are smaller than current node, then go to left subtree
            elif p.val < curr.val and q.val < curr.val:
                curr = curr.left
            # p and q are in different subtrees now, so current node MUST be the LCA
            else:
                return curr