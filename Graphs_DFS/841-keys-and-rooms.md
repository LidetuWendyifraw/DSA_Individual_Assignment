LeetCode 841 — Keys and Rooms (Medium)

class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        visited = set()
        stack = [0]

        while stack:
            room = stack.pop()

            if room in visited:
                continue

            visited.add(room)

            for key in rooms[room]:
                if key not in visited:
                    stack.append(key)

        return len(visited) == len(rooms)

https://leetcode.com/problems/keys-and-rooms/submissions/2223300636

1. Problem in my own words
I have a collection of rooms, and each room contains keys that allow me to unlock other rooms.

I return True if I can visit all rooms; otherwise, I return False.


2. Key idea / pattern
I used DFS (Depth-First Search) with an iterative stack.

My idea is to start from room 0 and explore every room I can reach using the available keys.

I use:
- stack to store rooms I need to visit.
- visited to remember which rooms I have already visited.
I use a set for visited because checking whether a room has already been visited is O(1) on average.

3. Step-by-step approach
1. I initialize an empty set:
   visited = set()
   
   
   This stores the rooms I have already visited.
2. I initialize the stack with room 0:
   stack = [0]
      I start from room 0 because it is the only room initially available.
3. I use while stack to continue exploring while there are rooms waiting to be visited.
4. I remove the most recently added room:
   room = stack.pop()
   
   
   Since I use pop(), I follow the DFS approach.
5. I check whether the room is already visited:
   if room in visited:
       continue
   
   
   If I have already visited it, I skip it to avoid processing it again.
6. Otherwise, I add the room to visited:
   visited.add(room)
7. I loop through all the keys inside the current room:
   for key in rooms[room]:
8. If a key leads to a room I haven't visited, I add that room to the stack.
9. Once the stack becomes empty, I have explored every room reachable from room 0.
10. Finally, I compare the number of visited rooms with the total number of rooms:
    return len(visited) == len(rooms)
    
    
    If both lengths are equal, I visited every room.


4. Walkthrough
Consider this example:
rooms = [[1], [2], [3], []]


The rooms contain:
- Room 0 has a key to room 1.
- Room 1 has a key to room 2.
- Room 2 has a key to room 3.
- Room 3 has no keys.
Step 1: Initialize
visited = set()
stack = [0]


Step 2: Visit room 0

I remove room 0:
room = stack.pop()


I add it to visited:
visited = {0}


Room 0 contains key 1, so I add it to the stack:
stack = [1]


Step 3: Visit room 1

I remove room 1 and mark it visited.
visited = {0, 1}
stack = [2]


Step 4: Visit room 2

I remove room 2 and mark it visited.
visited = {0, 1, 2}
stack = [3]


Step 5: Visit room 3

I remove room 3 and mark it visited.
visited = {0, 1, 2, 3}
stack = []


The stack is now empty, so the loop stops.

Step 6: Final comparison
len(visited) == len(rooms)


This becomes:
4 == 4


Therefore, I return:
True


5. Complexities
Time Complexity: O(V + E)
- V represents the total number of rooms.
- E represents the total number of keys across all rooms.
- I visit each room at most once.
- I examine every key in each visited room.
- Set membership checks and insertions take O(1) on average.
Therefore, the total time complexity is O(V + E).

Space Complexity: O(V)
- The visited set can store up to V rooms.
- The stack can also contain up to O(V) room numbers.
- Therefore, the total auxiliary space is O(V).


6. Edge cases
- If there is only one room, I return True because room 0 is already visited.
- If room 0 has no keys and other rooms exist, I return False.
- If multiple rooms contain keys to the same room, the visited set prevents repeated processing.
- If some rooms cannot be reached from room 0, I return False.


7. Mistakes
- I might forget to use a visited set, which could cause the same room to be processed repeatedly.
- I must start with stack = [0] because room 0 is the starting room.
- I must use stack.pop() to remove the most recently added room, following DFS.