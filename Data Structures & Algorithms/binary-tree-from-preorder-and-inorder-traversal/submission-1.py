# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_dict = {}
        for i in range(len(inorder)):
            inorder_dict[inorder[i]] = i
        
        pre_idx = 0

        def helper(left, right):
            nonlocal pre_idx;   # declare pre_idx as a global variable

            if left > right:    # no nodes left in subtree on the left side, return back up
                return None
            
            # get the root val from preorder and iterate pre_idx up
            root_val = preorder[pre_idx]   
            pre_idx += 1

            # create the parent node and get its index in inorder list
            root = TreeNode(root_val)
            mid = inorder_dict[root_val]

            # build left and right subtrees from root recursively
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)

            return root
        
        # run helper, which will run recursively by itself, to build whole tree
        return helper(0, len(inorder) - 1)