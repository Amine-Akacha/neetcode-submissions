# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode
        tail = dummy
        f = list1
        s = list2
        while f and s:
            if f.val <= s.val:
                tail.next = f
                f = f.next
            else:
                tail.next = s
                s = s.next
            tail = tail.next
        
        tail.next = s if s else f
        return dummy.next