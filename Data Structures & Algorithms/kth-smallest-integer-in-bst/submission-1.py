# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        values = []
        self.bfs(root, values)
        print(values)
        return values[k-1]

    def bfs(self, node, values):
        if not node:
            return
        
        self.bfs(node.left, values)
        values.append(node.val)
        self.bfs(node.right, values)
        
        