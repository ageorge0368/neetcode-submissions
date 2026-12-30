# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # neetcode solution
        # iterative DFS

        n = 0       # number of elements visited
        stack = []
        curr = root

        # inorder traversal
            # inorder traversal of a BST will ALWAYS return the values in ascending order!!!
        # while current is not null and stack is not empty
        # in the beginning, stack is empty, so curr MUST be not NULL...
        while curr or stack:
            # left
            while curr:
                stack.append(curr)   # add the smaller elements in the stack (left subtree)
                curr = curr.left    # always keep going left until you can't (i.e. reach a NULL child)
            
            # current node
            curr = stack.pop()  # pop current node, which will output the node values INORDER!!
            n += 1      # update count of elements seen
            if n == k:      # if we've reached the k-th smallest element, then return curr.val
                return curr.val
            
            # right -> will only go right after processing the current node
            curr = curr.right