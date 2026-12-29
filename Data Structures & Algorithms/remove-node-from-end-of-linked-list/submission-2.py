# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # best approach
        # Two-pass Approach
        # First pass: find size
        sz = 0
        temp = head
        while temp:
            sz += 1
            temp = temp.next
        
        # Second pass: delete element
        target = sz - n + 1
        dummy = ListNode()
        dummy.next = head
        head = dummy
        for _ in range(target-1):   # iterate up till the node right before removal
            head = head.next    
        head.next = head.next.next  # point that node to point to the node after the removed node

        return dummy.next   # return from head