class Solution:
    def getIntersectionNode(self, headA, headB):
        # I use two pointers, one for each linked list.
        # When a pointer reaches the end, I move it to the head of the other list.
        # If the lists intersect, both pointers will eventually meet at the intersection node.

        p1 = headA
        p2 = headB

        while p1 != p2:
            if p1:
                p1 = p1.next
            else:
                p1 = headB

            if p2:
                p2 = p2.next
            else:
                p2 = headA

        return p1


# Time Complexity: O(m + n) - Both pointers traverse the two lists at most twice.
# Space Complexity: O(1) - Only two pointers are used.