#Problem 2

# Find the middle of the linked list using slow and fast pointers.
# This splits the list into two halves.

# Reverse the second half of the list.
# Doing this makes it easy to merge nodes from the front and back alternately.

# Merge the two halves one-by-one:
# Take one node from the first half (first), then one from the reversed second half (second), and repeat.

#T: O(n)
#S: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        if not head or not head.next:
            return

        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        slow2 = slow.next
        prev = None
        slow.next = None

        while slow2:
            temp = slow2.next
            slow2.next = prev
            prev = slow2
            slow2 = temp

        left, right = head, prev

        while right:
            temp1, temp2 = left.next, right.next
            left.next = right
            right.next = temp1
            left = temp1
            right = temp2
