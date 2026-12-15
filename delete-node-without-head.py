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
        x.data=x.next.data
        x.next=x.next.next
        # code here
        