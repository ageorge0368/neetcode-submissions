# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # neetcode Solution
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:    # slow and fast pointers meet each other at some point in the cycle
                return True

        # when the fast pointer reaches the end of the list before the slow pointer, if a cycle DNE
        return False