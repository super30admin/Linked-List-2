// Time Complexity :O(1) and O(N) in worst case
// Space Complexity :O(h) where h is height of tree
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this :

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
    Stack<TreeNode> stack;
    public BSTIterator(TreeNode root) {
        this.stack = new Stack<>();
        while(root != null){
            this.stack.push(root);
            root = root.left;
        }
    }

    public int next() {
        TreeNode top = this.stack.pop();
        if(top.right != null){
            TreeNode right = top.right;
            while(right != null){
                this.stack.push(right);
                right = right.left;
            }
        }
        return top.val;
    }

    public boolean hasNext() {
        return this.stack.size()>0;
    }
}

/**
 * Your BSTIterator object will be instantiated and called as such:
 * BSTIterator obj = new BSTIterator(root);
 * int param_1 = obj.next();
 * boolean param_2 = obj.hasNext();
 */