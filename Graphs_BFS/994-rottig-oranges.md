LeetCode 994 — Rotting Oranges (Medium)

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        from collections import deque

        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh = 0
        minutes = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue and fresh > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))

            minutes += 1

        return minutes if fresh == 0 else -1

    
https://leetcode.com/problems/rotting-oranges/submissions/2224754760


1. Problem in my own words
I am given a grid containing three types of cells:
- 0: Empty cell.
- 1: Fresh orange.
- 2: Rotten orange.
Every minute, a rotten orange makes its neighboring fresh oranges rotten. Only oranges directly above, below, left, or right can affect each other.

My task is to calculate how many minutes it takes until all fresh oranges become rotten.

If some fresh oranges can never become rotten, I return -1.

2. Key idea / pattern
I use Multi-Source Breadth-First Search (BFS) with a queue.

The important idea is that all initially rotten oranges start spreading at the same time.

Instead of starting BFS separately from every rotten orange, I put all of them into one queue.

I process the queue level by level:
- First level: All initially rotten oranges spread.
- Second level: The newly rotten oranges spread.
- Third level: The next group spreads.
Each level represents one minute.

I also maintain a fresh counter so I can immediately know when every fresh orange has become rotten.

3. Step-by-step approach
Step 1: Import deque
from collections import deque

I use deque because it supports efficient removal from the front using popleft().

Step 2: Initialize variables
rows, cols = len(grid), len(grid[0])
queue = deque()
fresh = 0
minutes = 0


- rows stores the number of rows.
- cols stores the number of columns.
- queue stores the positions of rotten oranges.
- fresh counts all fresh oranges.
- minutes tracks how many minutes have passed.

Step 3: Find all rotten and fresh oranges
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 2:
            queue.append((r, c))
        elif grid[r][c] == 1:
            fresh += 1


I visit every cell.

If I find a rotten orange, I add its position to the queue.

If I find a fresh orange, I increase the fresh counter.

This is important because I need to start spreading from every initially rotten orange simultaneously.

Step 4: Define the four directions
directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]


These represent:
- (1, 0): Down
- (-1, 0): Up
- (0, 1): Right
- (0, -1): Left
I use these directions to check the four neighboring cells.

Step 5: Start BFS
while queue and fresh > 0:


I continue while:
- There are rotten oranges available to spread.
- At least one fresh orange remains.
If there are no fresh oranges, I don't need to continue.

Step 6: Process one minute at a time
for _ in range(len(queue)):
    r, c = queue.popleft()


This is one of the most important parts of the solution.

len(queue) captures the number of rotten oranges currently in the queue.

I process exactly that many oranges before moving to the next minute.

Why?

Because oranges that become rotten during this minute should only start spreading in the next minute.

Step 7: Check neighboring cells
for dr, dc in directions:
    nr, nc = r + dr, c + dc


I calculate the neighboring position using the current position and each direction.

Step 8: Check whether the neighbor is a fresh orange
if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:


I check three conditions:
1. The row is inside the grid.
2. The column is inside the grid.
3. The neighboring cell contains a fresh orange.
Step 9: Make the fresh orange rotten
grid[nr][nc] = 2
fresh -= 1
queue.append((nr, nc))


When I find a fresh orange:
- I change its value to 2.
- I decrease the fresh counter.
- I add its position to the queue.
Notice that I change it to 2 immediately.

This prevents another rotten orange from processing the same fresh orange again.

Step 10: Increase the minutes
minutes += 1


After processing all oranges that were in the queue at the beginning of this level, one minute has passed.

Step 11: Return the answer
return minutes if fresh == 0 else -1


If every fresh orange became rotten, I return the number of minutes.

Otherwise, some fresh oranges were unreachable, so I return -1.

4. Walkthrough
Consider this example:
grid = [
    [2, 1, 1],
    [1, 1, 0],
    [0, 1, 1]
]


Initially:
- I find one rotten orange.
- I count six fresh oranges.
- I put the rotten orange's position into the queue.
- minutes = 0.
Minute 1

The initial rotten orange spreads to its fresh neighbors.

Two fresh oranges become rotten.
- fresh = 4
- minutes = 1
Minute 2

The two newly rotten oranges spread to their fresh neighbors.

Two more fresh oranges become rotten.
- fresh = 2
- minutes = 2
Minute 3

The newly rotten oranges spread again.

The final two fresh oranges become rotten.
- fresh = 0
- minutes = 3
Now the while loop stops because fresh > 0 is false.

Final answer:
3


5. Complexities
Let:
- R = number of rows.
- C = number of columns.
Time Complexity:
- Initial grid traversal: O(R times C).
- BFS: O(R times C).
Each cell is added to the queue at most once, and each rotten orange checks four directions.

Therefore:

boxed{O(R times C)}


Space Complexity:
- Queue: O(R times C) in the worst case.
- Directions list: O(1).
Therefore:

boxed{O(R times C)}


6. Edge cases
1. No fresh oranges: I return 0 because no time is needed.
2. No rotten oranges but fresh oranges exist: I return -1.
3. All oranges are already rotten: I return 0.
4. Some fresh oranges are unreachable: I return -1.
5. Only one cell: I return 0 if it is empty or rotten, and -1 if it is fresh.


7. Mistakes
- I might start BFS separately for every rotten orange instead of adding all initial rotten oranges to one queue.
- I might forget to use range(len(queue)), causing oranges that become rotten during the current minute to spread immediately.
- I might forget to decrease fresh when an orange becomes rotten.