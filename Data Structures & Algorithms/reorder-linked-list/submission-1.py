# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # neetcode solution
        # find midpoint using slow and fast pointers
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next  # pointer to second list
        slow.next = None    # sever the list into two halves

        # reverse second half
        prev = None
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp
        
        # merge two halves
        first = head
        second = prev

        while second:   # second half of list will most likely be smaller than first
            tmp1 = first.next
            tmp2 = second.next
            first.next = second     # point next to the second list
            second.next = tmp1      # point next to the next element in the first list
            first = tmp1            # move to the next element in the first list
            second = tmp2           # move to the next element in second list
