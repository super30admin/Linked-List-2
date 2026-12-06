class BSTIterator:

    def __init__(self, root):
        # I use a stack to store the nodes while moving through the tree.
        # I push all the left nodes first because they contain the smallest values.
        # Whenever next() is called, I return the top node and then move to its right subtree.

        self.stack = []
        self.pushLeft(root)

    def pushLeft(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()

        if node.right:
            self.pushLeft(node.right)

        return node.val

    def hasNext(self) -> bool:
        return len(self.stack) > 0


# Time Complexity:
# __init__: O(h)
# next(): O(1) amortized
# hasNext(): O(1)
# Space Complexity: O(h) - Stack stores nodes along the tree height.