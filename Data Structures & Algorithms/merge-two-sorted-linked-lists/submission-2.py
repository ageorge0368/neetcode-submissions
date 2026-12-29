# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # neetcode Solution
        dummy = ListNode()  # stores no value, its next node is the start of the list!
        tail = dummy

        while l1 and l2:    # while either is NOT null
            if l1.val < l2.val: # if l1 is smaller than l2, then point next value to l1 and move l1 up
                tail.next = l1
                l1 = l1.next
            else:       # else point next value to l2 and move l2 up
                tail.next = l2
                l2 = l2.next
            tail = tail.next    # always move tail up to add new nodes!
        
        if l1:  # if l2 is empty now but l1 has elements still, then make tail point to rest of l1
            tail.next = l1
        elif l2:    # else, rest of tail will point to l2
            tail.next = l2

        return dummy.next   # dummy.next will be the start of the list
