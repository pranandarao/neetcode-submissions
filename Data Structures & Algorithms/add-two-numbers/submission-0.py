# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        curr = ListNode()
        head = curr

        carry = 0

        while l1 and l2:
            v = l1.val + l2.val + carry
            carry = v // 10
            curr.val = v % 10
            if l1.next or l2.next or carry > 0:
                curr.next = ListNode()
                curr = curr.next
            l1 = l1.next
            l2 = l2.next
        
        while l1:
            v = l1.val + carry
            carry = v // 10
            curr.val = v % 10
            if l1.next or carry > 0:
                curr.next = ListNode()
                curr = curr.next
            l1 = l1.next
        
        while l2:
            v = l2.val + carry
            carry = v // 10
            curr.val = v % 10
            if l2.next or carry > 0:
                curr.next = ListNode()
                curr = curr.next
            l2 = l2.next
        
        if carry:
            curr.val = carry
        return head

        