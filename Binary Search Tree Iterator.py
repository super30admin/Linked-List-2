#Problem 1

# In the constructor, push all nodes from root to the leftmost leaf onto the stack.
# For next(), pop the top node from the stack as the result.
# If the popped node has a right child, push all nodes from the right child down to its leftmost descendant.
# Return the popped node's value.
# For hasNext(), return true if the stack is not empty.

#T: O(1) for each function call.
#S: O(h), Where n is the number of nodes and h is the height of the given tree.


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.stack = []
        self.dfs(root)

    def dfs(self, root):
        while root:
            self.stack.append(root)
            root = root.left

    def next(self) -> int:
        res = self.stack.pop()
        curr = res.right
        self.dfs(curr)
        return res.val
        

    def hasNext(self) -> bool:
        return len(self.stack) > 0


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()