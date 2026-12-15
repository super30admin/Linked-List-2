# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if head is None or head.next is None:
            return
        nodelist=[]
        curr=head
        while curr is not None:
            nodelist.append(curr)
            curr=curr.next

        l=0
        r=len(nodelist)-1
        while l<r:
            nodelist[l].next=nodelist[r]
            l+=1
            if l<r:
                nodelist[r].next=nodelist[l]
                r-=1
        nodelist[l].next=None

