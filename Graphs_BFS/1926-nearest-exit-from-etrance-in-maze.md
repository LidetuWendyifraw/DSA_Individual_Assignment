LeetCode 1926 — Nearest Exit from Entrance in Maze (Medium)


class Solution:
    def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:
        from collections import deque

        rows, cols = len(maze), len(maze[0])
        queue = deque([(entrance[0], entrance[1], 0)])
        visited = {(entrance[0], entrance[1])}

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue:
            r, c, steps = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == "." and (nr, nc) not in visited:
                    if nr == 0 or nr == rows - 1 or nc == 0 or nc == cols - 1:
                        return steps + 1

                    visited.add((nr, nc))
                    queue.append((nr, nc, steps + 1))

        return -1

https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/submissions/2224756819

1. Problem in my own words
I am given a maze containing:
- "+": A wall that I cannot pass through.
- ".": An empty cell that I can walk through.
I am also given an entrance position.
If I cannot reach any exit, I return -1.


2. Key idea / pattern
I use Breadth-First Search (BFS).

BFS is useful here because I need the shortest path in a maze where every movement costs one step.

The important idea is that BFS explores positions according to their distance from the entrance:
- First, I explore positions one step away.
- Then, I explore positions two steps away.
- Then, three steps away.
Therefore, the first exit I encounter must be the nearest exit.

I also use a visited set to avoid visiting the same position repeatedly.
3. Step-by-step approach
Step 1: Import deque
from collections import deque


I use deque as my queue because removing elements from the front with popleft() takes O(1) time.

Step 2: Initialize the dimensions and queue
rows, cols = len(maze), len(maze[0])
queue = deque([(entrance[0], entrance[1], 0)])


I calculate the number of rows and columns.

Then I add the entrance to the queue.

Notice that each queue element contains three values:
(row, column, steps)


I store the number of steps alongside the position so I can track the distance from the entrance.

Initially, the number of steps is 0.

Step 3: Initialize visited
visited = {(entrance[0], entrance[1])}


I immediately mark the entrance as visited.

This prevents BFS from returning to the entrance later.

Step 4: Define the four directions
directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]


I use these directions to move:
- Down
- Up
- Right
- Left
Step 5: Start BFS
while queue:
    r, c, steps = queue.popleft()


As long as the queue is not empty, I remove the next position.

I get:
- r: Current row.
- c: Current column.
- steps: Distance traveled from the entrance.
Step 6: Explore neighboring positions
for dr, dc in directions:
    nr, nc = r + dr, c + dc


I calculate the coordinates of each neighboring cell.

Step 7: Validate the neighboring position
if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == "." and (nr, nc) not in visited:


I only continue if:
1. The row is inside the maze.
2. The column is inside the maze.
3. The cell is empty (".").
4. I have not visited this position before.
Step 8: Check whether the neighbor is an exit
if nr == 0 or nr == rows - 1 or nc == 0 or nc == cols - 1:
    return steps + 1


This is the most important part.

A position is on the boundary if:
- Its row is 0.
- Its row is the last row.
- Its column is 0.
- Its column is the last column.
If the neighboring position satisfies any of these conditions, I have found an exit.

Why do I return steps + 1?

Because I am currently at a position whose distance is steps.

Moving to its neighbor requires one additional step.

Important: I don't need to check whether the entrance is an exit because I only check neighboring cells, not the starting position itself.

Step 9: Mark the neighbor as visited and add it to the queue
visited.add((nr, nc))
queue.append((nr, nc, steps + 1))


If the neighbor is not an exit, I mark it as visited and add it to the queue.

Its distance is steps + 1 because moving to it costs one step.

Step 10: Return -1 if no exit exists
return -1


If the queue becomes empty, I have explored every reachable empty cell without finding an exit.

Therefore, I return -1.
4. Walkthrough
Consider this example:
maze = [
    ["+", "+", ".", "+"],
    [".", ".", ".", "+"],
    ["+", "+", "+", "."]
]

entrance = [1, 2]


Initially:
queue = deque([(1, 2, 0)])
visited = {(1, 2)}


Starting position

I am at (1, 2) with 0 steps.

I check its four neighbors:
- Down: (2, 2) is a wall.
- Up: (0, 2) is empty and on the boundary.
- Right: (1, 3) is a wall.
- Left: (1, 1) is empty.
I find (0, 2) is an exit.

Therefore:
return 0 + 1


Final answer:
1


I return immediately because BFS guarantees that the first exit found has the shortest distance.
5. Complexities
Let:
- R= number of rows.
- C= number of columns.
Time Complexity:
- Initializing the queue and visited set: O(1).
- Each reachable cell is added to the queue at most once.
- Each cell checks four directions, which takes O(1).
Therefore:

boxed{O(R times C)}


Space Complexity:
- Queue: O(R times C)in the worst case.
- Visited set: O(R times C)in the worst case.
- Directions list: O(1).
Therefore:

boxed{O(R times C)}


6. Edge cases
1. Exit next to entrance: I return 1.
2. Entrance is on the boundary: I don't count it as an exit.
3. No reachable exit: I return -1.
4. Walls block every possible path: BFS eventually empties the queue, and I return -1.
5. Multiple exits: BFS returns the first one found, which is guaranteed to be the nearest.
7. Mistakes
- I might count the entrance itself as an exit, even though the problem explicitly excludes it.
- I might forget to mark the entrance as visited.
- I might forget to check that the neighboring cell is "." before adding it to the queue.
- I might return steps instead of steps + 1, forgetting that I am moving one additional cell.