# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        merged, itr = None, None
        while list1 != None or list2 != None:
            if list1 != None and list2 != None:
                if list1.val > list2.val:
                    if merged == None:
                        merged, itr = list2,list2
                    else:
                        itr.next = list2
                        itr = itr.next
                    list2 = list2.next
                else:
                    if merged == None:
                        merged, itr = list1,list1
                    else:
                        itr.next = list1
                        itr = itr.next
                    list1 = list1.next
            elif list1 == None:
                if merged == None:
                    merged, itr = list2,list2
                else:
                    itr.next = list2
                return merged
            else:
                if merged == None:
                    merged, itr = list1,list1
                else:
                    itr.next = list1
                return merged