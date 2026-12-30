# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1
        head = list1 if list1.val < list2.val else list2
        t = None

        while list1 is not None and list2 is not None:
            if list1.val < list2.val:
                if not t:
                    t = list1
                else:
                    t.next = list1
                    t = t.next
                list1 = list1.next
            else:
                if not t:
                    t = list2
                else:
                    t.next = list2
                    t = t.next
                list2 = list2.next
        if list1:
            t.next = list1
        elif list2:
            t.next = list2
        
        return head