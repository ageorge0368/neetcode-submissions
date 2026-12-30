# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # BFS with deque!!!
        if not root:
            return []
        
        # python does NOT have a queue class, only a deque!!!!
        q = deque([root])       # deques MUST always initialize with an iterable (list, tuple, string)
        # # or do this:
        # q = deque()
        # q.append(root)

        ret_list = []
        while q:
            level_list = []
            for i in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                level_list.append(node.val)
            ret_list.append(level_list)
        return ret_list

