# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # two pass approach, first find length of linked list
        # then remove the (length - n) node from the list
        length = 0
        tail = head
        while tail != None:
            tail = tail.next
            length += 1             # get the length of the linked list
        
        dummy = ListNode()
        dummy.next = head   # dummy node before going into head
        remove = length - n         # becomes node right before the one to delete
        t2 = dummy
        count = 0       # since we're starting at dummy, count is 0, count is 1 AT head!
        while t2 != None:
            if count == remove: # right before node to remove
                t2.next = t2.next.next
                break
            t2 = t2.next
            count += 1
        
        return dummy.next