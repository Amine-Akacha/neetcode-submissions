# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = list1
        curr2 = list2
        new = ListNode()
        tail = new

        while curr1 or curr2:
            if curr1 and curr2 and curr1.val <= curr2.val:
                tail.next = curr1
                curr1 = curr1.next
                tail = tail.next
            elif curr2 and curr1 and curr2.val <= curr1.val:
                tail.next = curr2
                curr2 = curr2.next
                tail = tail.next
            elif not curr1:
                while curr2:
                    tail.next = curr2
                    curr2 = curr2.next
                    tail = tail.next
            elif not curr2:
                while curr1:
                    tail.next = curr1
                    curr1 = curr1.next
                    tail = tail.next
        return new.next