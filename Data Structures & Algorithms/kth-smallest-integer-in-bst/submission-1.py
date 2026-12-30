# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # recursive solution
            # self.n and self.result used since they become attributes of Solution class
            # attributes of solutions are MUTABLE, 
            # meaning that they can change (like lists)
            # without self. , integers, bools, char, str, tuple are IMMUTABLE,
            # and CANNOT be changed by reference!
        self.n = 0       # count of elements seen
        self.result = -1

        def inorder(node):
            if not node:
                return
            
            # left
            inorder(node.left)

            # current
            self.n += 1
            if self.n == k:
                self.result = node.val
                return
            
            # right
            inorder(node.right)
        
        inorder(root)
        return self.result