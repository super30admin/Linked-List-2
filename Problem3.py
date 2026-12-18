# Time Complexity : O(1)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Update the given node value to it next node value
#          2. Now the given node holds the value of its next pointer, so just delete the duplicate next node.

''' Structure of Linked List Node
		class Node:
		    def __init__(self, data):  
		        self.data = data
		        self.next = None
'''
class Solution:
    def deleteNode(self, x):
        # code here
        x.data = x.next.data
        x.next = x.next.next