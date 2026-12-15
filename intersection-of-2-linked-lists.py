# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        currA=headA
        currB=headB
        while currA !=currB:
            currA=currA.next
            currB=currB.next
            if currA is None and currB is None:
                return None
            if currA is None:
                currA=headB
            if currB is None:
                currB=headA
        return currA
        