# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        if head.next is None:
            return head
        if head.next.next is None:
            return head.next
        while current is not None and current.next is not None:
            current = current.next.next
            head = head.next
        return head
        