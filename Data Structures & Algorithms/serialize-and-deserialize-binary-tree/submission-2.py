# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []

        def helper(root):
            if not root:
                res.append('N,')
                return
            
            res.append(str(root.val) + ',')

            helper(root.left)
            helper(root.right)
        
        helper(root)
        # print(res)

        res_string = "".join(res)
        # print(res_string)
        return res_string
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # root is empty
        if data == "N,":
            return None

        # delimited string to a list
        res = data.split(",")
        res = res[:-1]
        # print(res)
        
        # get root node
        root = TreeNode(int(res[0]))
        res_node = root
        counter = 1 # index to help count res list

        def helper(node):
            nonlocal counter

            # make the left subtree first, only makes nodes on valid nodes, skipping over Null nodes
            if res[counter] != "N":
                node.left = TreeNode(int(res[counter]))
                counter += 1
                helper(node.left)
            else:
                counter += 1  # Skip 'N'

            # Only AFTER left is completely done, build the right subtree
            if res[counter] != "N":
                node.right = TreeNode(int(res[counter]))
                counter += 1
                helper(node.right)
            else:
                counter += 1  # Skip 'N'
            
            # cannot work since initially left and right are Null, so children won't be made, leading to next call running helper on a Null value instead of a node..
            # if root.left is not None:
            #     root.left = TreeNode(int(res[counter]))
            #     counter += 1
            
            # if root.right is not None:
            #     root.right = TreeNode(int(res[counter]))
            #     counter += 1
            
            # helper(root.left)
            # helper(root.right)
        
        helper(root)

        return res_node