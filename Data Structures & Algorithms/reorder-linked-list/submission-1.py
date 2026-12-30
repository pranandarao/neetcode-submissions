# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        slow_prev = None
        fast = head

        while fast and fast.next:
            slow_prev = slow
            slow = slow.next
            fast = fast.next.next
        
        if slow_prev is None:
            return
        slow_prev.next = None
        list1 = head
        list2 = self.reverseList(slow)

        while list1:
            t1 = list1.next
            t2 = list2.next
            list1.next = list2
            list2.next = t1
            list1 = t1
            list2 = t2
        if list2:
            while head.next:
                head = head.next
            head.next = list2           

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr != None:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return prev
        