334. increasing triplet sequence medium: Array (String)

class Solution:
def increasingTriplet(self, nums: list[int]) -> bool:
first= float('inf')
second=float('inf')
for i in nums:
if i<=first:
first=i
elif i<=second:  
 second=i
elif first<second<i:
return True
return False

https://leetcode.com/problems/increasing-triplet-subsequence/submissions/2214046458

1. The problem in my own words
   This problem gives us an array of integers and asks us to check whether there are three numbers that appear in increasing order. The numbers don't need to be next to each other, but their original positions must be maintained.
2. Key idea / pattern
   For this problem, I used a greedy approach with two variables, first and second, to keep track of the smallest possible values for the first and second numbers of an increasing triplet.
3. Step-by-step approach
4. First, I initialize both variables with infinity so that any number in the array can update them.
5. I loop through the array.
6. If the current number is smaller than or equal to first, I update first.
7. Otherwise, if the current number is smaller than or equal to second, I update second.
8. Otherwise, if the current number is greater than both variables, it means we have found an increasing triplet, so I return True.
9. If the loop finishes without finding a triplet, I return False.
10. Walkthrough
    Let's take:
    nums = [2, 1, 5, 0, 4, 6]

Initially, both variables are infinity.
Current number First Second
2 2 ∞
1 1 ∞
5 1 5
0 0 5
4 0 4
6 0 4

When we reach 6, it is greater than both first and second, meaning we have found the triplet [0, 4, 6]. Therefore, we return True. 5. Complexities

- Time complexity: O(n) because we only traverse the array once.
- Space complexity: O(1) because we only use two variables and don't create any additional data structures.

6. Edge cases

- Empty array: False.
- Array with fewer than three elements: False.
- Strictly decreasing array: False.
- Array with duplicate values only: False.
- Strictly increasing array: True.

7. Mistakes
   I didn't encounter any mistakes in this solution. The important thing is to use <= when updating the variables because the problem requires strictly increasing numbers, meaning duplicates cannot form a valid triplet.
