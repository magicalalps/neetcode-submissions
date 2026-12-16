# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        l1 = list1
        l2 = list2
        itr = None
        head = None
        while l1 != None or l2 != None:
            temp = None
            if l1== None or (l1!= None and l2 != None and l1.val > l2.val):
                temp = l2
                l2 = l2.next
            elif l2 == None or (l1!= None and l2 != None and l1.val <= l2.val):
                temp = l1
                l1 = l1.next
            else:
                break
            if itr == None:
                itr = temp
                head = itr
            else:
                itr.next = temp
                itr = itr.next
        return head

                