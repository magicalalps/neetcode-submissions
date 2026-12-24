# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head == None or head.next == None:
            return False
        if head == head.next:
            return True
        a,b = head, head.next
        while b != None and b.next != None:
            if a == b:
                return True
            a = a.next
            b = b.next.next
        return False