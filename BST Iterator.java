// Time Complexity : next() is O(1) on average, hasNext() is O(1)
// Space Complexity : O(h), for the stack
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// I need to return the values of a BST in sorted order, one at a time, which is its inorder traversal.
// Instead of storing the whole traversal first, I use a stack and do it step by step.
// My recursive method pushes a node and all its left children, although it actually uses a while loop.
// In the constructor, I call it on the root, so the smallest value sits on top of the stack.
// In next(), I pop the top node, which is the next smallest value.
// Before returning it, I push its right child and that child's left side, because those values come next.
// hasNext() just checks whether my stack still has anything in it.
// Each node is pushed and popped only once, so next() is O(1) on average.
/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class BSTIterator {
    Stack<TreeNode> stk;
    public BSTIterator(TreeNode root) {
        stk=new Stack<>();
        recursive(root);

    }
    public void recursive(TreeNode root){
        while(root!=null){
            stk.push(root);
            root=root.left;
        }
    }
    
    public int next() {
        TreeNode result=stk.pop();
        recursive(result.right);
        return result.val;
    }
    
    public boolean hasNext() {
        return !stk.isEmpty();
    }
}

/**
 * Your BSTIterator object will be instantiated and called as such:
 * BSTIterator obj = new BSTIterator(root);
 * int param_1 = obj.next();
 * boolean param_2 = obj.hasNext();
 */
