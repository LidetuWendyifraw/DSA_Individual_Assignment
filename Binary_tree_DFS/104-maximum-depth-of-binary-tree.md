104. Maximum Depth of Binary Tree: Easy (Tree / DFS / Recursion)

class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        return 1 + max(left, right)

https://leetcode.com/problems/maximum-depth-of-binary-tree/submissions/2220760382

1. The problem in my own words

This problem gives me the root of a binary tree. My task is to find and return its maximum depth.

The maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

2. Key idea / pattern

For this problem, I used Recursion and Depth-First Search (DFS).

The main idea is to calculate the maximum depth of the left subtree and the right subtree separately, then return the larger depth plus 1 for the current node.

I also used a base case to stop the recursion whenever I reach an empty node (None).

3. Step-by-step approach
1. First, I checked whether the current node is None. If it is, I return 0 because an empty subtree has no depth.
2. I recursively calculated the depth of the left subtree using self.maxDepth(root.left).
3. I recursively calculated the depth of the right subtree using self.maxDepth(root.right).
4. I compared both depths using Python's max() function.
5. I added 1 to account for the current root node.
6. Finally, I returned the result.

4. Walkthrough

Let's take:
root = [3, 9, 20, None, None, 15, 7]


First, I call:
self.maxDepth(root)


Step 1: Calculate the left subtree depth

I visit node 9.

Since node 9 has no children:
- self.maxDepth(root.left) returns 0.
- self.maxDepth(root.right) returns 0.
Therefore:
1 + max(0, 0) = 1


The left subtree returns 1.

Step 2: Calculate the right subtree depth

I visit node 20.

It has two children: 15 and 7.

Both children have no children, so each returns 0.

Therefore, node 20 calculates:
1 + max(0, 0) = 1


Then node 20 returns:
1 + max(1, 1) = 2


The right subtree returns 2.

Step 3: Calculate the final depth

Now I return to the original root node 3.

At this point:
- left = 1
- right = 2
I calculate:
1 + max(1, 2)


Finally, I return:
3


5. Complexities

Time Complexity: O(n)
- I visit every node in the binary tree exactly once.
- Each node performs a constant number of operations.

Space Complexity: O(h)
- Recursive function calls use the call stack.
- The maximum number of active recursive calls depends on the height of the tree.
- For a balanced tree, the space complexity is O(log n).
- For a completely unbalanced tree, it can reach O(n).


6. Edge cases
- When the tree is empty (None), I return 0.
- When the tree contains only the root node, I return 1.
- When the tree is balanced, I correctly calculate its maximum depth.
- When the tree is completely unbalanced, I continue recursively until I reach the last node.

7. Mistakes
The most important thing I understood was that I don't need to manually count the levels of the tree. Instead, I let recursion calculate the depth of each subtree and return the larger one.