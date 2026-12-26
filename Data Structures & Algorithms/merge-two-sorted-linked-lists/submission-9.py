# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        merged_list = ListNode()
        merged_list_head = merged_list
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                merged_list_head.next = list1
                merged_list_head = merged_list_head.next
                list1 = list1.next
            else:
                merged_list_head.next = list2
                merged_list_head = merged_list_head.next
                list2 = list2.next
        merged_list_head.next = list1 or list2
        return merged_list.next

      





            
        