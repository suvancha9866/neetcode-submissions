# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        setty1 = set()
        setty2 = set()
        curr = head
        while curr != None:
            if curr.val in setty1 and curr.next in setty2:
                return True
            setty1.add(curr.val)
            setty2.add(curr.next)
            curr = curr.next
        return False

        