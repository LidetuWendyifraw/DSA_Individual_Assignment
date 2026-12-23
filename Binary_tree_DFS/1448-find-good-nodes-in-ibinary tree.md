LeetCode 1448 — Count Good Nodes in Binary Tree (Medium)

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, max_val):
            if not node:
                return 0

            count = 1 if node.val >= max_val else 0
            max_val = max(max_val, node.val)

            count += dfs(node.left, max_val)
            count += dfs(node.right, max_val)

            return count

        return dfs(root, float('-inf'))

https://leetcode.com/problems/count-good-nodes-in-binary-tree/submissions/2223283446

1. Problem in my own words
I need to count how many good nodes exist in a binary tree.
A node is considered good if its value is greater than or equal to every node value along the path from the root to that node.


2. Key idea / pattern
I used DFS (Depth-First Search) with recursion.

My idea is to keep track of the maximum value encountered along the current path.

Whenever I visit a node, I compare its value with the maximum value passed from its parent.
- If node.val >= max_val, the current node is good, so I count it.
- Otherwise, I don't count it.
- Then I update the maximum value and pass it to the left and right children.

3. Step-by-step approach
1. I created a recursive function called dfs(node, max_val).
2. If the current node is None, I return 0 because there is no node to count.
3. I check whether the current node is good:
   count = 1 if node.val >= max_val else 0
4. If the node is good, count becomes 1. Otherwise, it stays 0.
5. I update the maximum value:
   max_val = max(max_val, node.val)
6. I recursively visit the left child and add its good-node count to count.
7. I do the same for the right child.
8. Finally, I return the total count.
9. I start the recursion with:
   dfs(root, float('-inf'))
   
   
   I use negative infinity because the root should always be considered a good node, regardless of its value.

4. Walkthrough
Consider this tree:
        3
       / \
      1   4
     /   / \
    3   1   5


I start with:
dfs(root, float('-inf'))


Step 1: Node 3
- Current maximum: negative infinity.
- 3 >= -inf is True.
- I count node 3.
- Updated maximum: 3.
Step 2: Node 1
- Current maximum: 3.
- 1 >= 3 is False.
- I don't count node 1.
- Maximum remains 3.
Step 3: Node 3
- Current maximum: 3.
- 3 >= 3 is True.
- I count this node.
- Maximum remains 3.
Step 4: Node 4
- Current maximum: 3.
- 4 >= 3 is True.
- I count node 4.
- Updated maximum: 4.
Step 5: Node 1
- Current maximum: 4.
- 1 >= 4 is False.
- I don't count it.
Step 6: Node 5
- Current maximum: 4.
- 5 >= 4 is True.
- I count node 5.
My good nodes are:
[3, 3, 4, 5]


Therefore, the answer is:
4


5. Complexities
Time Complexity: O(n)
- I visit every node exactly once.
- At each node, I perform constant-time comparisons and updates.
- Python's max() with two arguments takes O(1) time.
Space Complexity: O(h)
- The recursive calls use stack space depending on the height of the tree.
- For a balanced tree, this is O(log n).
- For a completely skewed tree, this is O(n).
6. Edge cases
- If the tree contains only one node, the answer is 1.
- If all nodes have the same value, every node is good.
- If all child nodes have smaller values than their ancestors, they won't be counted.
- If the tree contains negative values, float('-inf') still allows the root to be counted correctly.


7. Mistakes
- I might compare the current node only with its parent. However, I must compare it with the maximum value encountered anywhere along the path from the root.
