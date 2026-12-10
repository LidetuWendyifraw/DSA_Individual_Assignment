1732. find the highest altitiude: easy  prefix-sum

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        result=[0]*(len(gain)+1)
        maximum=float(-inf)
        for i in range(0,len(gain)+1):
            if i==0:
                result[i]=0
            else:                
                result[i]=result[i-1]+gain[i-1]
            maximum=max(maximum,result[i])
        return maximum 

https://leetcode.com/problems/find-the-highest-altitude/submissions/2214258921

1. The problem in my own words
I need to find the highest altitude reached during a trip.

I start at altitude 0, and each value in gain tells me how much my altitude increases or decreases after traveling to the next point.

I need to return the maximum altitude reached, including the starting altitude.


2. Key idea / pattern
I use the prefix sum technique.

The idea is that each altitude depends on the previous altitude plus the current gain.

For example:
- Starting altitude = 0
- First gain = -5 → altitude = -5
- Second gain = 1 → altitude = -4
- Third gain = 5 → altitude = 1
I keep calculating the cumulative sum and tracking the maximum value.


3. Step-by-step approach
1. I create a list called result with len(gain) + 1 positions because I need to include the starting altitude.
2. I initialize maximum with negative infinity so that I can track the highest altitude.
3. I loop from 0 to len(gain) inclusive.
4. If i == 0, I set result[i] = 0 because the starting altitude is zero.
5. Otherwise, I calculate the current altitude using:
   result[i] = result[i-1] + gain[i-1]
6. I update maximum using the current altitude.
7. Finally, I return maximum.


4. Walkthrough
I use this example:
gain = [-5, 1, 5, 0, -7]
Initially:
result = [0, 0, 0, 0, 0, 0]maximum = -inf
Now I calculate each altitude:
- i = 0: Starting altitude is 0.
- i = 1: 0 + (-5) = -5.
- i = 2: -5 + 1 = -4.
- i = 3: -4 + 5 = 1.
- i = 4: 1 + 0 = 1.
- i = 5: 1 + (-7) = -6.
My final altitude list becomes:
result = [0, -5, -4, 1, 1, -6]
The maximum altitude is 1.
Therefore, I return: 1



5. Complexities
Time Complexity: O(n)

I visit every position in the gain list once.

Space Complexity: O(n)

I create the result list with n + 1 elements to store all the altitudes.

6. Edge cases
- If gain = [], I return 0 because I never leave the starting altitude.
- If all gains are negative, I return 0 because the starting altitude is the highest.
- If all gains are positive, I return the final altitude because it is the highest.

7. Mistakes
My implementation is correct. However, I can optimize the space complexity.

I don't actually need to store every altitude in the result list. I only need the current altitude and the maximum altitude.