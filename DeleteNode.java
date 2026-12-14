// Time Complexity :O(1)
// Space Complexity :O(1)
// Did this code successfully run on Leetcode : No
// Any problem you faced while coding this : No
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

        x.data = x.next.data;
        x.next = x.next.next;
    }
}