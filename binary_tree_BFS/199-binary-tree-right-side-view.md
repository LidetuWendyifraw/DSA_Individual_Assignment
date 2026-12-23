LeetCode 199 — Binary Tree Right Side View (Medium)

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        result = []

        def dfs(node, level):
            if not node:
                return

            if level == len(result):
                result.append(node.val)

            dfs(node.right, level + 1)
            dfs(node.left, level + 1)

        dfs(root, 0)
        return result

https://leetcode.com/problems/binary-tree-right-side-view/submissions/2223285482


1. Problem in my own words
I need to return the values of the nodes that are visible when looking at a binary tree from the right side.

For every level, I only need to include the rightmost node.

2. Key idea / pattern
I used DFS (Depth-First Search) with recursion.

My idea is to visit the right subtree before the left subtree.

This is important because I want to find the rightmost node at every level first.

I also use the level variable to track the current depth and the result list to store the visible nodes.

3. Step-by-step approach
1. I initialize an empty list called result to store the right-side view.
2. I create a recursive function dfs(node, level).
3. If the current node is None, I stop that recursive call.
4. I check whether the current level equals the length of result:
   if level == len(result):
       result.append(node.val)
   
   
   This means I haven't added a node for this level yet, so I add the current node.
5. I recursively visit the right child first:
   dfs(node.right, level + 1)
6. Then I visit the left child:
   dfs(node.left, level + 1)
7. I start DFS from the root at level 0.
8. Finally, I return result.

4. Walkthrough
Consider this tree:
        1
       / \
      2   3
       \   \
        5   4


I start with:
result = []
dfs(root, 0)


Step 1: Node 1
- Current level: 0
- Length of result: 0
- Since 0 == 0, I append 1.
result = [1]


Step 2: Node 3

I visit the right child first.
- Current level: 1
- Length of result: 1
- Since 1 == 1, I append 3.
result = [1, 3]


Step 3: Node 4

I visit the right child of node 3.
- Current level: 2
- Length of result: 2
- Since 2 == 2, I append 4.
result = [1, 3, 4]


Step 4: Node 2

After finishing the right subtree, I visit the left subtree of node 1.
- Current level: 1
- Length of result: 3
- Since 1 != 3, I don't append node 2.
Step 5: Node 5

I visit the right child of node 2.
- Current level: 2
- Length of result: 3
- Since 2 != 3, I don't append node 5.
My final result is:
[1, 3, 4]


5. Complexities
Time Complexity: O(n)
- I visit every node exactly once.
- Checking the level and appending to the list take O(1) time per node.
Space Complexity: O(h) for the recursion stack, plus O(w) for the result list, where:
- h is the height of the tree.
- w is the number of levels in the tree.
The overall auxiliary space is O(h), since the result contains at most O(h) values.


6. Edge cases
- If the tree is empty, I return an empty list.
- If the tree contains only one node, I return that node's value.
- If a node has no right child, I still find the rightmost available node by exploring the left subtree.
- If the tree is completely skewed to the left or right, I return every node along that path.


7. Mistakes
- I might visit the left child first, but that could cause me to record the wrong node for a level.
- I must visit the right child before the left child so that the rightmost available node gets recorded first.
