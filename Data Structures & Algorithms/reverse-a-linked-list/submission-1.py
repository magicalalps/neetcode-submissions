# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None or head.next == None:
            return head
        left = head
        right, itr = head.next, head.next

        left.next = None

        while right.next != None:
            right = right.next
            itr.next = left
            left = itr
            itr = right
        right.next = left
        head = right
        return head


        