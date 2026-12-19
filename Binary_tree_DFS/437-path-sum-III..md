437. Path Sum III: Medium (Tree / DFS / Recursion)

class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        def dfs(node, current_sum):
            if not node:
                return 0

            current_sum += node.val
            count = 1 if current_sum == targetSum else 0

            count += dfs(node.left, current_sum)
            count += dfs(node.right, current_sum)

            return count

        def count_paths(node):
            if not node:
                return 0

            return (
                dfs(node, 0)
                + count_paths(node.left)
                + count_paths(node.right)
            )

        return count_paths(root)

https://leetcode.com/problems/path-sum-iii/submissions/2220764551

1. The problem in my own words

This problem gives me the root of a binary tree and a targetSum.

My task is to count how many different paths have a sum equal to the given targetSum.


2. Key idea / pattern

For this problem, I used Depth-First Search (DFS) and Recursion with two separate helper functions.

The main idea is to consider every node as a possible starting point of a path and calculate all possible downward path sums from that node.

I used two functions:
- dfs() to calculate the path sums starting from a particular node.
- count_paths() to visit every node and consider it as a new starting point.
This allows me to find paths starting from anywhere in the tree, not just from the root.

3. Step-by-step approach
1. First, I created a helper function called dfs(node, current_sum) to calculate the number of valid paths starting from the given node.
2. Inside dfs(), I checked whether the current node is None. If it is, I return 0 because there is no path.
3. I added the current node's value to current_sum.
4. I initialized count using a conditional expression:
   - If current_sum == targetSum, I set count = 1.
   - Otherwise, I set count = 0.
5. I recursively searched the left subtree and added its valid paths to count.
6. I did the same for the right subtree.
7. I returned the total number of valid paths found from the current starting node.
8. Next, I created another helper function called count_paths(node) to consider every node as a possible starting point.
9. If the current node is None, I return 0.
10. Otherwise, I add three results:
    - dfs(node, 0) to count all valid paths starting from the current node.
    - count_paths(node.left) to consider every node in the left subtree as a starting point.
    - count_paths(node.right) to consider every node in the right subtree as a starting point.
11. Finally, I call count_paths(root) and return the total number of valid paths.


4. Walkthrough

Let's take the following example:
root = [10, 5, -3, 3, 2, None, 11, 3, -2, None, 1]targetSum = 8


First, I start with count_paths(root).

Step 1: Start from node 10

I call:
dfs(10, 0)


The current sum becomes:

10

Since 10 is not equal to the target sum of 8, the count remains 0.

I continue searching its children.

Step 2: Start from node 5

When count_paths() reaches node 5, it considers it as another starting point.

I call:
dfs(5, 0)


The current sum becomes:

5

I continue to its children.
- Node 3: Current sum = 5 + 3 = 8. This is a valid path, so count = 1.
- Node -2: Current sum = 5 + (-2) = 3. No match.
I also explore the other branch:
- Node 2: Current sum = 5 + 2 = 7.
- Node 1: Current sum = 5 + 2 + 1 = 8. This is another valid path.
Therefore, starting from node 5, I find two valid paths:
- 5 → 3
- 5 → 2 → 1
Step 3: Start from node -3

I consider node -3 as another starting point.

Its child is 11.

The current sum becomes:

-3 + 11 = 8

This gives me another valid path:

-3 → 11

Step 4: Combine all results

I have found three valid paths:
1. 5 → 3
2. 5 → 2 → 1
3. -3 → 11
Therefore, the final result is:
3


5. Complexities

Time Complexity: O(n²)
Space Complexity: O(n)


6. Edge cases
- When the tree is empty, I return 0.
- When the target sum is equal to a single node's value, I count that node as a valid path.
- When the tree contains negative values, I still calculate the sums correctly.
- When multiple paths have the same sum, I count each valid path separately.
- When the target sum is 0, I also consider paths whose node values add up to zero.
7. Mistakes and observations 

The most important thing I understood was why I needed two separate recursive functions.
My dfs() function only considers paths starting from a particular node, while count_paths() makes sure that every node gets a chance to become a starting point.