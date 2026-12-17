#Problem 3

#We're given a node and we want to delete it without head access.
# We copy the next node's value into the current and bypass the next node.
# Alters the value of the current node (not true deletion). Can’t be used when duplicates or references to original data matter.

#T: O(1)
#S: O(1)


''' Structure of Linked List Node
		class Node:
		    def __init__(self, data):  
		        self.data = data
		        self.next = None
'''
class Solution:
    def deleteNode(self, x):
        if x is None or x.next is None:
            return
        
        x.data = x.next.data
        x.next = x.next.next