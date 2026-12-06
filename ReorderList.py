class Solution:
    def reorderList(self, head):
        # I first find the middle of the linked list using slow and fast pointers.
        # Then I reverse the second half of the list.
        # Finally, I merge both halves by taking one node from each side.

        if not head or not head.next:
            return

        slow = head
        fast = head

        # Find the middle
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse the second half
        second = slow.next
        slow.next = None

        prev = None

        while second:
            next_node = second.next
            second.next = prev
            prev = second
            second = next_node

        # Merge both halves
        first = head
        second = prev

        while second:
            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1

            first = temp1
            second = temp2


# Time Complexity: O(n) - Finding the middle, reversing, and merging take linear time.
# Space Complexity: O(1) - Everything is done by changing the existing links.