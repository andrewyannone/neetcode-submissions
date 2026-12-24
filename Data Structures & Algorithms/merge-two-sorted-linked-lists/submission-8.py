# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        sorted_list = ListNode()
        sorted_head = sorted_list
        while list1 and list2:
            if list1.val <= list2.val:
                sorted_head.next = list1
                list1 = list1.next
            else:
                sorted_head.next = list2
                list2 = list2.next
            sorted_head = sorted_head.next
        sorted_head.next = list1 or list2
        return sorted_list.next






            
        