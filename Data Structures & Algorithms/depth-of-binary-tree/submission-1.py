# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        x = self.recurse(root)
        #print(x)
        return x
    
    def recurse(self, node):
        if not node:
            return 0

        return 1 + max(self.recurse(node.left), self.recurse(node.right))

        