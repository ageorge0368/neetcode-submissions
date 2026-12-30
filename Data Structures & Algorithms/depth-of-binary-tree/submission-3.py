# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # neetcode solution 2
            # iterative BFS
        if not root:
            return 0

        level = 0
        q = deque([root])   # add the root node initially

        while q:    # while the q is not empty
            for i in range(len(q)):        # for every node in the q -> meaning every node in current level
                node = q.popleft()         # get rid of the earliest element
                if node.left:              # if that node has a left child, then add it to the q
                    q.append(node.left)
                if node.right:             # same for the right child
                    q.append(node.right)
            level += 1          # iterate level once all previous level nodes are popped
        return level    # gets max depth of the tree