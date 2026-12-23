LeetCode 1372 — Longest ZigZag Path in a Binary Tree (Medium)

class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        self.longest = 0

        def dfs(node, left, right):
            if not node:
                return

            self.longest = max(self.longest, left, right)

            dfs(node.left, right + 1, 0)
            dfs(node.right, 0, left + 1)

        dfs(root, 0, 0)
        return self.longest

https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/submissions/2223281418    

1. Problem in my own words
I need to find the longest ZigZag path in a binary tree.

I need to return the maximum number of edges in any ZigZag path.

2. Key idea / pattern
I used DFS (Depth-First Search) with recursion.

My idea is to keep track of two possible ZigZag paths at every node:
- left: The length of the ZigZag path if my next move is to the left.
- right: The length of the ZigZag path if my next move is to the right.
Whenever I move left, I continue the previous right-side path. Whenever I move right, I continue the previous left-side path.


3. Step-by-step approach
1. I initialized self.longest = 0 to store the longest ZigZag path found so far.
2. I created a recursive function dfs(node, left, right).
3. If the current node is None, I stop that recursive call.
4. I update self.longest by comparing it with the current left and right lengths.
5. When I move to the left child:
   - I use right + 1 because I am changing direction from right to left.
   - I reset the other value to 0.
6. When I move to the right child:
   - I use left + 1 because I am changing direction from left to right.
   - I reset the other value to 0.
7. I start DFS from the root with both lengths initialized to 0.
8. Finally, I return self.longest.

4. Walkthrough
Imagine this path:
      1
       \
        2
       /
      3
       \
        4


I start with:
dfs(root, 0, 0)


At node 1:
left = 0
right = 0


I move right to node 2:
dfs(node.right, 0, left + 1)


The values become:
left = 0
right = 1


At node 2, I move left to node 3:
dfs(node.left, right + 1, 0)


The values become:
left = 2
right = 0


At node 3, I move right to node 4:
dfs(node.right, 0, left + 1)


The values become:
left = 0
right = 3


My longest ZigZag path is now 3 edges.

Therefore:
return 3


5. Complexities
Time Complexity: O(n)
- I visit every node exactly once.
- At each node, I perform constant-time operations using max().
Space Complexity: O(h)
- The recursive calls use stack space depending on the height of the tree.
- In a balanced tree, the height is O(log n).
- In a completely skewed tree, the height is O(n).


6. Edge cases
- If the tree contains only one node, the answer is 0 because there are no edges.
- If the tree contains only left children, the answer is 1 because I cannot alternate directions.
- If the tree contains only right children, the answer is also 1.
- If the tree contains an alternating left-right path, I return its number of edges.


7. Mistakes
- I might think left and right represent the total number of left and right edges. They actually represent two different ZigZag path lengths.
- I must reset the opposite direction to 0 because continuing in the same direction would break the ZigZag pattern.