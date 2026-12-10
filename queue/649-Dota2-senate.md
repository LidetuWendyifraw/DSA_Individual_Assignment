649. Dota2 senate medium: Queue

from collections import deque

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        radiant = deque()
        dire = deque()

        n = len(senate)

        for i in range(n):
            if senate[i] == "R":
                radiant.append(i)
            else:
                dire.append(i)

        while radiant and dire:
            r = radiant.popleft()
            d = dire.popleft()

            if r < d:
                radiant.append(r + n)
            else:
                dire.append(d + n)

        return "Radiant" if radiant else "Dire"

https://leetcode.com/problems/dota2-senate/submissions/2214079694

1. The problem in my own words
This problem gives us a string containing two types of senators: R (Radiant) and D (Dire).

Each senator can ban one senator from the opposite team. Once banned, that senator cannot participate in future rounds.

The process continues until all remaining senators belong to one team.

We need to return "Radiant" or "Dire" depending on which team wins.

2. Key idea / pattern
For this problem, I used the Queue (FIFO) data structure.

The idea is to keep track of the positions of the remaining senators using two queues:
- radiant: Stores the positions of Radiant senators.
- dire: Stores the positions of Dire senators.
The senator with the smaller position acts first because they appear earlier in the original string.
3. Step-by-step approach

1. First, I initialize two queues to store the positions of both teams.
2. I traverse the string and add each senator's index to the corresponding queue.
3. I use a while loop that continues as long as both queues are not empty.
4. I remove the first senator from each queue because they are the next two senators to act.
5. I compare their positions.
6. If the Radiant senator has a smaller position, they ban the Dire senator. I add the Radiant senator back to the queue with n added to their position.
7. Otherwise, the Dire senator bans the Radiant senator, and I add the Dire senator back with n added to their position.
8. When one queue becomes empty, the other team wins.


4. Walkthrough
Let's take:
senate = "RDD"



Initially:
radiant = [0]dire = [1, 2]



- First, Radiant at position 0 acts before Dire at position 1, so Radiant bans that Dire senator. Radiant returns to the queue at position 0 + 3 = 3.
- Now the queues are radiant = [3] and dire = [2].
- Dire at position 2 acts before Radiant at position 3, so Dire bans Radiant.
- The Radiant queue becomes empty.
Therefore, we return "Dire".

5. Complexities
- Time complexity: O(n) because each senator enters and leaves the queue a limited number of times before being banned or winning.
- Space complexity: O(n) because we store the positions of the senators in two queues.

6. Edge cases
- Only Radiant senators: "RRR" → "Radiant".
- Only Dire senators: "DDD" → "Dire".
- One senator from each team: "RD" → "Radiant".
- Dire appears before Radiant: "DR" → "Dire".
- Multiple alternating senators: "RDRD".


7. Mistakes / important observations

The most important part of this problem is understanding why we add n to the winning senator's position.
We do this because after finishing the current round, that senator gets another turn in the next round.
Adding n places them after all the senators in the current round, allowing us to maintain the correct order of turns.