# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        if current is None:
            return head
        while current.next is not None:
            if current.val == current.next.val:
                current.next = current.next.next
                continue
            current = current.next
        return head
        