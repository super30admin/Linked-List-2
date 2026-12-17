#Problem 4

#Compute the lengths m and n of both lists.
# Identify the longer list and advance its pointer by |m - n| nodes.
# Move both pointers forward one step at a time.
# When they point to the same node, return it. If they both reach null, return null.

#T: O(n+m)
#S: O(1), Where m is the length of the first list and n is the length of the second list.


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        def getLength(head):
            length = 0
            while head:
                length += 1
                head = head.next
            return length

        m = getLength(headA)
        n = getLength(headB)
        l1, l2 = headA, headB

        if m < n:
            m, n = n, m
            l1, l2 = l2, l1

        while m - n:
            m -= 1
            l1 = l1.next

        while l1 != l2:
            l1 = l1.next
            l2 = l2.next

        return l1