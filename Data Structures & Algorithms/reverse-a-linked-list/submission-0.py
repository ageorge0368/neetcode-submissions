# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # neetcode Solution
        prev = None
        curr = head

        while curr: # while curr is NOT null
            nxt = curr.next       # temp variable store curr.next
            curr.next = prev      # set curr.next to previous pointer (switching the link)
            prev = curr           # make previous pointer point to the current node   (moving prev to curr)
            curr = nxt            # make current pointer point to the next node (moving curr to next)
        return prev