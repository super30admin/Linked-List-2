# Time Complexity : O(n)
# Space Complexity : O(h)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. To control the recursion use an over-the-hood stack.
#          2. Push all the left nodes of a given node i.e., do inorder traversal, by the end of the first call, the smallest number sits on top of the stack.
#          3. From the second call onward, stack will have the next smallest node at the top.


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.stack = []
        self.inorder(root) # O(h)

    def inorder(self, node):
        while node:
            self.stack.append(node)
            node = node.left
        
        
    def next(self) -> int: #Amortized time per call O(1), worst case O(h) if the current node has right children of total height h from the root
        node = self.stack.pop()
        self.inorder(node.right)
        return node.val

    def hasNext(self) -> bool: # O(1) for all calls
        return len(self.stack) != 0


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()