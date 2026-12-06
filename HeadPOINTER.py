class Solution:
    def deleteNode(self, del_node):
        # Since I don't have access to the previous node, I copy the next node's value.
        # Then I connect the current node to the node after it.
        # This removes the current node's value from the list without needing the head pointer.

        del_node.data = del_node.next.data
        del_node.next = del_node.next.next


# Time Complexity: O(1) - Only two pointer/value updates are needed.
# Space Complexity: O(1) - No extra space is used.