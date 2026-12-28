// Time Complexity : O(m + n), where m and n are the lengths of the two lists
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// I need the first node that both lists share, which means the same node and not just the same value.
// The lists can have different lengths, so I first count the length of each one.
// I set pos to the head of the longer list and pos2 to the head of the shorter one.
// Then I move pos forward by the difference, so both pointers have the same number of nodes left.
// Now I move them together, one step at a time.
// The first time pos and pos2 are the same node, that is the intersection, so I return it.
// If they never match, pos reaches null, and I return null.
/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode(int x) {
 *         val = x;
 *         next = null;
 *     }
 * }
 */
public class Solution {
    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        int l1=0,l2=0;
        ListNode curr1=headA;
        ListNode curr2=headB;
        ListNode pos2=null;
        while(curr1!=null){
            l1++;
            curr1=curr1.next;
        }
        while(curr2!=null){
            l2++;
            curr2=curr2.next;
        }
        ListNode pos=null;
        int dif=0;
        if(l1>l2){
            dif=l1-l2;
            pos=headA;
            pos2=headB;
        }
        else{
            dif=l2-l1;
            pos=headB;
            pos2=headA;
        }
        int counter=0;
        while(counter<dif){
            pos=pos.next;
            counter++;
        }
        while(pos!=null){
            if(pos==pos2)return pos;
            else{
                pos=pos.next;
                pos2=pos2.next;
            }

        }
        return pos;
    }
}
