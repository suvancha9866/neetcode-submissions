# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        return self.queueing(p) == self.queueing(q)

    def queueing(self, node):
        if node == None:
            return None
        else:
            listy = [node.val]
            queue = deque([node])
        
        while len(queue) > 0:
            curr_node = queue.pop()
            if curr_node == None:
                listy.append(None)
                continue
                
            if curr_node.left == None:
                queue.append(None)
                listy.append(None)
            else:
                queue.append(curr_node.left)
                listy.append(curr_node.left.val)
            
            if curr_node.right == None:
                queue.append(None)
                listy.append(None)
            else:
                queue.append(curr_node.right)
                listy.append(curr_node.right.val)
        print(listy)
        return listy

        