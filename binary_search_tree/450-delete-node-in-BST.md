LeetCode 450 — Delete Node in a BST (Medium)

class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None

        if key < root.val:
            root.left = self.deleteNode(root.left, key)

        elif key > root.val:
            root.right = self.deleteNode(root.right, key)

        else:
            if not root.left:
                return root.right

            if not root.right:
                return root.left

            successor = root.right

            while successor.left:
                successor = successor.left

            root.val = successor.val
            root.right = self.deleteNode(root.right, successor.val)

        return root
    
https://leetcode.com/problems/delete-node-in-a-bst/submissions/2223289384

1. Problem in my own words
I need to delete a node with a given value key from a Binary Search Tree (BST).

A BST follows these rules:
- Values in the left subtree are smaller than the current node.
- Values in the right subtree are greater than the current node.

2. Key idea / pattern
I used BST Search + DFS Recursion.

My idea is to first find the node I want to delete by comparing key with the current node's value.

Once I find it, there are three possible situations:
1. The node has no left child.
2. The node has no right child.
3. The node has both left and right children.
The third case is the most important because I need to find a replacement node to maintain the BST structure.

I use the inorder successor, which is the smallest value in the right subtree.

3. Step-by-step approach
1. I first check whether root is None. If it is, I return None because there is nothing to delete.
2. I compare key with root.val.
3. If key is smaller, I search the left subtree:
   root.left = self.deleteNode(root.left, key)
4. If key is greater, I search the right subtree:
   root.right = self.deleteNode(root.right, key)
5. Otherwise, I have found the node that needs to be deleted.
6. I check whether the node has no left child:
   if not root.left:
       return root.right
   
   
   I return its right child because that child can take its place.
7. I check whether the node has no right child:
   if not root.right:
       return root.left
   
   
   I return its left child because that child can take its place.
8. If the node has both children, I find its inorder successor:
   successor = root.right
   
   while successor.left:
       successor = successor.left
   
   
   I start from the right child and keep moving left until I reach the smallest value in the right subtree.
9. I replace the current node's value with the successor's value:
   root.val = successor.val
10. Since the successor's original node is still in the tree, I delete it from the right subtree:
    root.right = self.deleteNode(root.right, successor.val)
11. Finally, I return root to preserve the updated tree.


4. Walkthrough
Consider this BST:
          5
         / \
        3   8
           / \
          6   9


Let's say:
key = 5


Step 1: Find the node

I compare 5 with the root value 5.

Since they are equal, I have found the node to delete.

Step 2: Check its children

The node has both a left child (3) and a right child (8).

Therefore, I cannot simply return one of its children.

Step 3: Find the inorder successor

I start from the right child:
successor = root.right


So:
successor = 8


I keep moving left:
while successor.left:
    successor = successor.left


I reach node 6.

Node 6 is the smallest value in the right subtree.

Step 4: Replace the current value
root.val = successor.val


Now the tree temporarily looks like:
          6
         / \
        3   8
           / \
          6   9


Step 5: Delete the duplicate successor

I call:
root.right = self.deleteNode(root.right, 6)


This finds the original node 6.

Since that node has no left child, I return its right child, which is None.

The final tree becomes:
          6
         / \
        3   8
             \
              9


Now the node with value 5 has been deleted, and the BST properties are preserved.

5. Complexities
Time Complexity: O(h)
- I search for the node using BST comparisons.
- Finding the inorder successor may require moving down the left side of the right subtree.
- Deleting the successor requires another search.
- Each operation follows a path through the tree, so the total remains O(h).
Here, h represents the height of the tree.
- Balanced BST: O(log n)
- Skewed BST: O(n)
Space Complexity: O(h)
- Recursive calls use stack space depending on the height of the tree.
- The successor-searching while loop uses O(1) extra space.

6. Edge cases
- If the tree is empty, I return None.
- If the node is a leaf, I delete it by returning None.
- If the node has only a left child, I return the left child.
- If the node has only a right child, I return the right child.
- If the node has two children, I replace it with its inorder successor.
- If the key doesn't exist, the tree remains unchanged.

7. Mistakes
- I might think I can simply delete a node with two children. However, I must replace it with a suitable value to preserve the BST properties.
- I must find the smallest value in the right subtree, not just choose the immediate right child.
- I must delete the original successor after copying its value; otherwise, I would have a duplicate.