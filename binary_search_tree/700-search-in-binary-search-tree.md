LeetCode 700 — Search in a Binary Search Tree (Easy)

class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root or root.val == val:
            return root

        if val < root.val:
            return self.searchBST(root.left, val)

        return self.searchBST(root.right, val)

https://leetcode.com/problems/search-in-a-binary-search-tree/submissions/2223292674

1. Problem in my own words
I need to search for a given value val inside a Binary Search Tree (BST).

If I find a node with that value, I return the node itself, including its subtree.


2. Key idea / pattern
I used BST Search with Recursion.

My idea is to take advantage of the BST property:
- If the target value is smaller than the current node, I only search the left subtree.
- If the target value is greater than the current node, I only search the right subtree.
- If the values are equal, I have found the target.
This allows me to avoid searching the entire tree.

3. Step-by-step approach
1. I first check whether root is None or whether its value matches val.
   if not root or root.val == val:
       return root
2. If the current node is None, the value doesn't exist, so I return None.
3. If the current node's value matches val, I return the current node.
4. If val is smaller than root.val, I recursively search the left subtree.
5. Otherwise, I recursively search the right subtree.
6. I return the result of the recursive call directly because I only need the subtree containing the target.

4. Walkthrough
Consider this BST:
        8
       / \
      3   10
     / \
    1   6


Let's search for:
val = 6


Step 1: Start at node 8
6 < 8


The target is smaller, so I move left.

Step 2: Reach node 3
6 > 3


The target is greater, so I move right.

Step 3: Reach node 6
root.val == val


The condition is true, so I return node 6.

My final result is the node containing 6.

If I searched for 5, the recursion would eventually reach None, and I would return None.

5. Complexities
Time Complexity: O(h)
- At each node, I perform one comparison and move into only one subtree.
- I don't visit both children.
- h represents the height of the tree.
For a balanced BST, this is O(log n).

For a completely skewed BST, this is O(n).

Space Complexity: O(h)
- Each recursive call uses stack space.
- A balanced BST requires O(log n) stack space.
- A completely skewed BST requires O(n) stack space.

6. Edge cases
- If the tree is empty, I return None.
- If the target is at the root, I return the root immediately.
- If the target is in the left subtree, I search left.
- If the target is in the right subtree, I search right.
- If the target doesn't exist, I eventually reach None.

7. Mistakes
- I might search both left and right subtrees, but that is unnecessary because the BST property tells me exactly where to search.