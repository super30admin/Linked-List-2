// Time Complexity : O(n), where n is the number of nodes in the list
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// I need the order first, last, second, second last and so on, without using an extra array.
// I break it into three steps: find the middle, reverse the second half, and merge the two halves.
// I move slow by one step and fast by two, so slow stops at the end of the first half.
// I set slow.next to null to cut the list into two parts.
// Then I reverse the second half using prev, curr and temp, so prev ends up at the old last node.
// Now I take one node from the first half and then one from the second, and link them in turns.
// I save temp1 and temp2 before changing any links, so I don't lose the rest of either list.
// I stop when the second half runs out, and the list is reordered in place.
/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public void reorderList(ListNode head) {
        ListNode slow=head;
        ListNode fast=head;
        while(fast.next!=null && fast.next.next!=null){
            slow=slow.next;
            fast=fast.next.next;
        }
        
        ListNode curr=slow.next;
        slow.next=null;
        ListNode prev=null;
        
        while(curr!=null){
            ListNode temp=curr.next;
            curr.next=prev;
            prev=curr;
            curr=temp;
        }
        

        slow=head;
        while(prev!=null){
            ListNode temp1=slow.next;
            ListNode temp2=prev.next;
            slow.next=prev;
            prev.next=temp1;
            
            slow=temp1;
            prev=temp2;

        }
    }
}
