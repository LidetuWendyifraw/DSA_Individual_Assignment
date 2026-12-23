LeetCode 547 — Number of Provinces (Medium)

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        visited = set()
        provinces = 0

        def dfs(city):
            visited.add(city)

            for neighbor in range(n):
                if isConnected[city][neighbor] == 1 and neighbor not in visited:
                    dfs(neighbor)

        for city in range(n):
            if city not in visited:
                dfs(city)
                provinces += 1

        return provinces

https://leetcode.com/problems/number-of-provinces/submissions/2223302637        

1. Problem in my own words
I am given n cities and a matrix called isConnected.

If isConnected[i][j] == 1, it means city i and city j are directly connected.


2. Key idea / pattern
I used DFS (Depth-First Search) with recursion.

My idea is to start DFS from every city that I haven't visited yet.

Whenever I start a new DFS, it means I have discovered a completely new province.

During DFS, I explore all cities connected to the current city and mark them as visited.

I use:
- visited to remember which cities I have already explored.
- provinces to count the separate groups of connected cities.


3. Step-by-step approach
1. I get the total number of cities:
   n = len(isConnected)
2. I initialize an empty set to track visited cities:
   visited = set()
3. I initialize provinces = 0 to count the number of separate provinces.
4. I create a recursive function dfs(city).
5. Inside DFS, I immediately mark the current city as visited:
   visited.add(city)
6. I loop through all possible neighboring cities:
   for neighbor in range(n):
7. I check two conditions:
   - The current city is connected to the neighboring city.
   - The neighboring city hasn't been visited yet.
   if isConnected[city][neighbor] == 1 and neighbor not in visited:
8. If both conditions are true, I recursively explore that neighboring city.
9. After defining DFS, I loop through every city:
   for city in range(n):
10. If a city hasn't been visited, I know I have found a new province. I start DFS from that city and increase provinces by one.
11. After checking every city, I return the total number of provinces.


4. Walkthrough
Consider this example:
isConnected = [
    [1, 1, 0],
    [1, 1, 0],
    [0, 0, 1]
]


This means:
- City 0 is connected to city 1.
- City 1 is connected to city 0.
- City 2 is only connected to itself.
Step 1: Initialize
visited = set()
provinces = 0


Step 2: Start with city 0

City 0 hasn't been visited, so I start DFS.
dfs(0)


I mark city 0 as visited:
visited = {0}


I check its neighbors and discover that city 1 is connected.

I recursively call:
dfs(1)


City 1 is marked visited:
visited = {0, 1}


There are no other unvisited connected cities.

DFS finishes, so I increase:
provinces = 1


Step 3: Check city 1

City 1 is already visited, so I skip it.

Step 4: Check city 2

City 2 hasn't been visited, so I start another DFS:
dfs(2)


I mark it visited:
visited = {0, 1, 2}


There are no other unvisited connected cities.

I increase:
provinces = 2


Step 5: Final result

All cities have been visited.
return 2


There are two provinces: {0, 1} and {2}.


5. Complexities
Time Complexity: O(n²)
- I loop through all n cities.
- Whenever I visit a city, I check all n possible neighbors.
- Each city is visited only once, but checking its neighbors takes O(n).
- Therefore, the total time complexity is O(n²).
Space Complexity: O(n)
- The visited set can store all n cities.
- The recursive DFS calls can also use up to O(n) stack space in the worst case.


6. Edge cases
- If there is only one city, I return 1.
- If every city is connected to every other city, I return 1.
- If no different cities are connected, I return n.
- If cities form several separate groups, I count each group as one province.


7. Mistakes
- I might count every city as a separate province. However, connected cities belong to the same province.
- I must mark a city as visited before exploring its neighbors to avoid repeatedly visiting it.
- I must check neighbor not in visited before making another recursive call.