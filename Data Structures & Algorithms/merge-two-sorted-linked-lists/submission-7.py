# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head_1 = list1
        head_2 = list2
        if not head_1:
            return head_2
        if not head_2:
            return head_1
        if head_1.val <= head_2.val:
            sorted_list = ListNode(head_1.val)
            head_1 = head_1.next
        else:
            sorted_list = ListNode(head_2.val)
            head_2 = head_2.next
        sorted_head = sorted_list
        while head_1 is not None and head_2 is not None:
            if head_1.val <= head_2.val:
                sorted_head.next = head_1
                sorted_head = sorted_head.next
                head_1 = head_1.next
            elif head_1.val > head_2.val and head_2 is not None:
                sorted_head.next = head_2
                sorted_head = sorted_head.next
                head_2 = head_2.next
        if head_1 is None:
            sorted_head.next = head_2
            sorted_head = sorted_head.next
            head_2 = head_2.next
        else:
            sorted_head.next = head_1
            sorted_head = sorted_head.next
            head_1 = head_1.next
        return sorted_list






            
        