LeetCode 872. Leaf-Similar Trees (Easy)

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def get_leaves(root):
            if not root:
                return []

            if not root.left and not root.right:
                return [root.val]

            return get_leaves(root.left) + get_leaves(root.right)

        return get_leaves(root1) == get_leaves(root2)
    
https://leetcode.com/problems/leaf-similar-trees/submissions/2223277112

1. Problem in my own words
I need to check whether two binary trees have the same leaf values in the same order.

A leaf is a node that has no left child and no right child.

The trees are leaf-similar if their leaf sequences are exactly equal.

2. Key idea / pattern
I used DFS (Depth-First Search) with recursion.

My idea is to visit every node and collect only the leaf values into a list.

Since DFS visits the left subtree before the right subtree, the leaf values are collected from left to right.

Finally, I compare the two lists.

3. Step-by-step approach
1. I created a helper function called get_leaves(root) to collect leaf values.
2. If the current node is None, I return an empty list because there is no node to process.
3. If the current node has no left or right child, I know it is a leaf, so I return its value inside a list.
4. Otherwise, I recursively collect the leaves from the left subtree and the right subtree.
5. I combine both lists using +.
6. Finally, I compare the leaf lists of both trees using ==.

4. Walkthrough
For example:
root1 = [3, 5, 1, 6, 2, 9, 8]
root2 = [3, 5, 1, 6, 7, 4, 2, 9, 8]


For the first tree, the leaf values are:
[6, 2, 9, 8]


For the second tree, the leaf values are:
[6, 7, 4, 9, 8]


My final comparison becomes:
[6, 2, 9, 8] == [6, 7, 4, 9, 8]


This returns False because the two lists are different.


5. Complexities
Time Complexity: O(n + m)
- I visit every node in both trees once.
- Combining lists with + takes time proportional to the number of elements being combined.
- Across the recursive calls, the total list-copying cost is O(n + m) for these trees.
Here, n and m represent the number of nodes in the two trees.

Space Complexity: O(n + m)
- I store the leaf values in lists.
- The recursion also uses stack space depending on the height of each tree.
- The returned lists require space proportional to the number of leaves.

6. Edge cases
- If both roots are None, both leaf lists are empty, so the result is True.
- If one tree is empty and the other is not, the result is False.
- If both trees contain only one node, their values must match.
- If both trees have the same leaf values but in a different order, the result is False.

7. Mistakes
- I might confuse a leaf with a node that has only one child. A leaf must have neither a left nor a right child.
- I should not compare all node values. I only need to compare leaf values.
