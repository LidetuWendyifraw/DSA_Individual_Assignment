LeetCode 1466 — Reorder Routes to Make All Paths Lead to the City Zero (Medium)

class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]

        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))

        visited = set()

        def dfs(city):
            visited.add(city)
            changes = 0

            for neighbor, direction in graph[city]:
                if neighbor not in visited:
                    changes += direction
                    changes += dfs(neighbor)

            return changes

        return dfs(0)

https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/submissions/2223304046

1. Problem in my own words
I am given n cities connected by n - 1 one-way roads.

I need to make sure that every city can reach city 0.

I can reverse the direction of some roads, and I need to return the minimum number of roads I must reverse.

2. Key idea / pattern
I used DFS (Depth-First Search) with an adjacency list.

My idea is to start from city 0 and explore every connected city.

The important trick is that I store each road twice in my graph, but with different direction values:
graph[a].append((b, 1))
graph[b].append((a, 0))


- 1 means the original road goes away from city 0 in the direction I am exploring. I must reverse it.
- 0 means the original road already points toward city 0. I don't need to reverse it.
I use DFS to explore all cities and count how many roads need to be reversed.


3. Step-by-step approach
Step 1: Build the graph
graph = [[] for _ in range(n)]


I create an empty adjacency list for every city.

Step 2: Store every connection in both directions
for a, b in connections:
    graph[a].append((b, 1))
    graph[b].append((a, 0))


This is the most important part of my solution.

For an original road a → b:
- From a to b, I store direction 1 because the road points away from city 0 when exploring in that direction.
- From b to a, I store direction 0 because the original road already points toward a.
Step 3: Initialize visited
visited = set()


I use this set to avoid visiting the same city repeatedly.

Step 4: Create DFS
def dfs(city):
    visited.add(city)
    changes = 0


I mark the current city as visited and initialize a counter for the reversals needed in its reachable neighboring cities.

Step 5: Explore the neighbors
for neighbor, direction in graph[city]:


I get two things:
- neighbor: The connected city.
- direction: Whether the road needs to be reversed.
Step 6: Check whether the neighbor is visited
if neighbor not in visited:


If I haven't visited that city, I explore it.

Step 7: Count the reversals
changes += direction
changes += dfs(neighbor)


First, I add direction because it tells me whether the current road needs reversing.

Then, I add the reversals needed in the neighbor's remaining connections.

Step 8: Return the answer
return changes


Finally, I start DFS from city 0:
return dfs(0)


4. Walkthrough
Consider this example:
n = 6

connections = [
    [0, 1],
    [1, 3],
    [2, 3],
    [4, 0],
    [4, 5]
]


I build the graph:
graph = [
    [(1, 1), (4, 0)],
    [(0, 0), (3, 1)],
    [(3, 1)],
    [(1, 0), (2, 0)],
    [(0, 1), (5, 1)],
    [(4, 0)]
]


Now I start:
dfs(0)


Step 1: City 0

I mark city 0 as visited.

Its neighbors are:
(1, 1)
(4, 0)


- City 1: Direction is 1, so I need to reverse this road.
- City 4: Direction is 0, so I don't need to reverse this road.
Step 2: Visit city 1

I add 1 to my changes because the road 0 → 1 needs reversing.

From city 1, I can explore city 3 with direction 1.

I need another reversal.

Step 3: Visit city 3

From city 3, I can explore city 2 with direction 0.

I don't need to reverse this road.

City 2 has no other unvisited neighbors.

Step 4: Return to city 0 and visit city 4

The road between city 4 and city 0 already points toward city 0.

So I don't add anything.

However, city 4 has a connection to city 5 with direction 1.

I need to reverse that road.

Step 5: Calculate the total

The roads I need to reverse are:
- 0 → 1
- 1 → 3
- 4 → 5
Therefore:
return 3


5. Complexities
Time Complexity: O(n)
- Building the adjacency list takes O(n) because there are n - 1 connections.
- DFS visits every city once.
- Every connection is explored at most twice because it is stored in both directions.
- Therefore, the total time complexity is O(n).
Space Complexity: O(n)
- The adjacency list stores two entries for every connection.
- The visited set can contain all n cities.
- The recursive DFS stack can also reach O(n) in the worst case.
Therefore, the overall auxiliary space complexity is O(n).


6. Edge cases
- If there is only one city, I return 0 because no roads need reversing.
- If every road already points toward city 0, I return 0.
- If every road points away from city 0, I reverse the necessary roads.
- If the roads have mixed directions, I count only the roads that need reversing.


7. Mistakes
- I might store only the original road directions. However, I need to explore in both directions, so I store every connection twice.
- I must understand why I assign 1 to the original direction and 0 to the reverse representation.
- I must mark a city as visited before exploring its neighbors to avoid revisiting it.
        