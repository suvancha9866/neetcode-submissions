# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = head
        curr = head
        while (curr != None):
            temp = curr.next
            if curr == head:
                curr.next = None
                prev = curr
                curr = temp
            else:
                curr.next = prev
                prev = curr
                curr = temp
        return prev