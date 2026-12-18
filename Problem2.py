# Time Complexity : O(n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. To get the sequence, we need to reverse the given list after the mid point. Define a reverse function for this.
#          2. Then set the next pointer for the first half and second half tails to None to avoid cycles. 
#          3. Update the next pointer of nodes from both list as per the given statement i.e., L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head:
            return None
            
        def reverse(node):
            curr = node
            prev = None

            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev
        
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        fast = reverse(slow.next)
        slow.next = None
        slow = head

        while fast:
            nxtS = slow.next
            slow.next = fast
            nxtF = fast.next
            fast.next = nxtS
            slow = nxtS
            fast = nxtF

