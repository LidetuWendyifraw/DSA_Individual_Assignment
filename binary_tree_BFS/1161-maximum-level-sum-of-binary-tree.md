LeetCode 1161 — Maximum Level Sum of a Binary Tree (Medium)

class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        from collections import deque

        queue = deque([root])
        max_sum = float('-inf')
        result = 1
        level = 1

        while queue:
            level_sum = 0

            for _ in range(len(queue)):
                node = queue.popleft()
                level_sum += node.val

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            if level_sum > max_sum:
                max_sum = level_sum
                result = level

            level += 1

        return result
    
https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/submissions/2223286778


1. Problem in my own words
I need to find the level in a binary tree that has the largest sum of node values.

The root is at level 1, its children are at level 2, and their children are at level 3.

I need to return the level number with the maximum sum.


2. Key idea / pattern
I used BFS (Breadth-First Search) with a queue.

My idea is to visit the tree level by level and calculate the sum of all node values at each level.

I use a queue to keep track of the nodes waiting to be processed.

I also maintain:
- max_sum: The largest level sum found so far.
- result: The level number with the largest sum.
- level: The current level number.

3. Step-by-step approach
1. I import deque because it allows me to efficiently remove nodes from the beginning of the queue.
2. I initialize the queue with the root:
   queue = deque([root])
3. I initialize max_sum with negative infinity so that even a level containing only negative values can become the maximum.
4. I initialize result = 1 to store the answer and level = 1 to track the current level.
5. I use while queue to continue processing until there are no more nodes.
6. At the beginning of each iteration, I reset level_sum = 0.
7. I use:
   for _ in range(len(queue)):
   
   
   This is important because the queue currently contains all the nodes belonging to the current level.
8. I remove each node using popleft() and add its value to level_sum.
9. If the node has a left or right child, I add that child to the queue for the next level.
10. After processing the entire level, I compare its sum with max_sum.
11. If the current level has a larger sum, I update max_sum and save the current level in result.
12. I increase level by one and continue.
13. Finally, I return result.


4. Walkthrough
Consider this tree:
          1
         / \
        7   0
       / \
      7  -8


I start with:
queue = deque([1])
max_sum = -inf
result = 1
level = 1


Step 1: Level 1

The queue contains:
[1]


I remove node 1 and calculate:
level_sum = 1


Since 1 > -inf, I update:
max_sum = 1
result = 1


I add its children to the queue:
[7, 0]


Step 2: Level 2

The queue contains:
[7, 0]


I process both nodes:
level_sum = 7 + 0
level_sum = 7


Since 7 > 1, I update:
max_sum = 7
result = 2


Their children are added to the queue:
[7, -8]


Step 3: Level 3

The queue contains:
[7, -8]


I process both nodes:
level_sum = 7 + (-8)
level_sum = -1


Since -1 is not greater than 7, I don't update the maximum.

The queue becomes empty.

My final answer is:
return 2


Level 2 has the maximum sum of 7.


5. Complexities
Time Complexity: O(n)
- I visit every node exactly once.
- popleft() takes O(1) time using deque.
- Adding children to the queue also takes O(1) per child.
- Calculating and comparing level sums takes constant time per node or level.
Space Complexity: O(w)
- The queue stores nodes waiting to be processed.
- In the worst case, it can contain all nodes at the widest level.
- Here, w represents the maximum width of the tree.
In the worst case, the space complexity is O(n).

6. Edge cases
- If the tree contains only one node, I return level 1.
- If all node values are negative, negative infinity allows me to find the correct maximum.
- If two levels have the same maximum sum, I keep the earlier level because I use > instead of >=.
- If the tree is empty, the problem's constraints guarantee that the root is not empty, so I don't need an additional empty-tree check.


7. Mistakes
- I might process the entire queue without separating levels. That's why I use for _ in range(len(queue)) to process only the nodes belonging to the current level.
- I must calculate len(queue) before processing the current level because processing nodes adds children to the queue.