// Time Complexity : O(n), where n is the number of nodes from x to the end of the list
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : Yes GeeksforGeeks version
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// I only get the node I have to delete, not the head, so I can't reach the node before it.
// Instead of removing x itself, I shift the values after it one step back.
// I copy the next node's data into the current node and move forward.
// I stop when x is the second last node.
// Then I copy the last node's data into it.
// Finally I set x.next to null, which removes the last node from the list.
/* Structure of Linked List Node
class Node
{
    int data ;
    Node next;
    Node(int d)
    {
        data = d;
        next = null;
    }
}
*/
class Solution {
    public void deleteNode(Node x) {
        // code here
        while(x.next.next!=null){
            x.data=x.next.data;
            x=x.next;
        }
        x.data=x.next.data;
        x.next=null;
    }
}
