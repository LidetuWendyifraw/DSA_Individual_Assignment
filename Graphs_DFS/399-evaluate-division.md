LeetCode 399 — Evaluate Division (Medium)

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        from collections import defaultdict

        graph = defaultdict(list)

        for (a, b), value in zip(equations, values):
            graph[a].append((b, value))
            graph[b].append((a, 1 / value))

        def dfs(start, end, visited):
            if start not in graph or end not in graph:
                return -1.0

            if start == end:
                return 1.0

            visited.add(start)

            for neighbor, value in graph[start]:
                if neighbor not in visited:
                    result = dfs(neighbor, end, visited)

                    if result != -1.0:
                        return value * result

            return -1.0

        return [dfs(a, b, set()) for a, b in queries]

https://leetcode.com/problems/evaluate-division/submissions/2223305068

1. Problem in my own words
I am given equations that describe relationships between variables and their division results.

If I cannot determine the answer, I return -1.0.

2. Key idea / pattern
I use DFS (Depth-First Search) with an adjacency list.

The important idea is that every equation gives me two directions.

For an equation:
a / b = 2.0


I store:
graph[a].append((b, 2.0))
graph[b].append((a, 1 / 2.0))

Each connection stores two things:
- The neighboring variable.
- The division value needed to move to that variable.
When answering a query, I use DFS to find a path from the starting variable to the ending variable and multiply the values along that path.

3. Step-by-step approach
Step 1: Build the graph
graph = defaultdict(list)

for (a, b), value in zip(equations, values):
    graph[a].append((b, value))
    graph[b].append((a, 1 / value))


I create an adjacency list using defaultdict(list).

I use zip() to process each equation together with its corresponding value.

For every equation, I store both the forward and reverse relationships.

Step 2: Define DFS
def dfs(start, end, visited):


I define a recursive function that searches for a path from start to end.

visited keeps track of variables I have already explored so I don't revisit them.

Step 3: Check whether the variables exist
if start not in graph or end not in graph:
    return -1.0


If either variable does not exist in my graph, I cannot calculate the division.

Step 4: Check whether both variables are the same
if start == end:
    return 1.0


Any existing variable divided by itself equals 1.0.

Step 5: Mark the current variable as visited
visited.add(start)


I mark the current variable so I don't visit it again during this search.

Step 6: Explore its neighbors
for neighbor, value in graph[start]:
    if neighbor not in visited:


I examine every neighbor connected to the current variable.

If I haven't visited that neighbor, I recursively search from that neighbor toward the destination.

Step 7: Multiply the results
result = dfs(neighbor, end, visited)

if result != -1.0:
    return value * result


This is the most important part.

The recursive call gives me the division result from neighbor to end.

I multiply it by the value from start to neighbor.

Then my recursive call calculates b / c, which is 3.

I multiply:
2 * 3


and get 6.

Step 8: Return -1 if no path exists
return -1.0


If I explore every possible neighbor and cannot reach the destination, I return -1.0.

Step 9: Answer all queries
return [dfs(a, b, set()) for a, b in queries]


I run DFS separately for every query.

I create a new empty set() for each query because each search needs its own visited variables.


4. Walkthrough
Consider these equations:
equations = [["a", "b"], ["b", "c"]]
values = [2.0, 3.0]

queries = [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"]]


Query 1: a / c

I start DFS at a.
- From a, I can reach b with value 2.0.
- From b, I can reach c with value 3.0.
- I have reached the destination, so DFS returns 1.0 from c to c.
- I multiply the values while returning from recursion.
The calculation becomes:
[
2.0 times 3.0 times 1.0 = 6.0
]

Answer: 6.0

Query 2: b / a

I start at b.
- From b, I can reach a with value 0.5.
- I have reached the destination.
Answer: 0.5

Query 3: a / e

Variable e does not exist in the graph.

Answer: -1.0

Query 4: a / a

Both variables are the same and a exists.

Answer: 1.0

Final output:
[6.0, 0.5, -1.0, 1.0]


5. Complexities
Let:
- (V) = number of unique variables.
- (E) = number of equations.
- (Q) = number of queries.
Time Complexity:
- Building the graph: (O(E)).
- One DFS query: (O(V+E)) in the worst case because I may explore the entire graph.


Space Complexity:
- Graph: (O(V+E)).
- Visited set: (O(V)) per query.
- Recursive call stack: (O(V)) in the worst case.
- Output list: (O(Q)).


6. Edge cases
1. Unknown variable: If either variable doesn't exist, I return -1.0.
2. Same variable: If the variable exists, dividing it by itself returns 1.0.
3. No connection: Both variables might exist but have no path connecting them. I return -1.0.
4. Reverse division: I use the reciprocal value when moving in the opposite direction.
5. Cycles: I use visited to prevent repeatedly exploring the same variables.

7. Mistakes
- I might forget to add the reverse relationship using 1 / value.
- I might forget to multiply the current edge value by the recursive result.
- I might forget to create a new visited set for every query.