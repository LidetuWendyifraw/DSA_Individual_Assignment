LeetCode 374 — Guess Number Higher or Lower (Easy)

class Solution:
    def guessNumber(self, n: int) -> int:
        left=0
        right=n
        while left<=right:
            mid=(left+right)//2
            if guess(mid)==-1:
                right=mid-1
            elif guess(mid)==1:
                left=mid+1
            else:
                return mid

https://leetcode.com/problems/guess-number-higher-or-lower/submissions/2224766865

1. Problem in my own words
I am given an integer n, and there is a hidden number between 1 and n.

I need to find that hidden number using the guess() API.

My task is to find the hidden number using as few guesses as possible.

2. Key idea / pattern
I use Binary Search.

Instead of checking every number one by one, I repeatedly divide the search range into half.

I maintain two pointers:
- left: The smallest possible hidden number.
- right: The largest possible hidden number.

3. Step-by-step approach
Step 1: Initialize the search boundaries
left = 0
right = n


I initialize two pointers to represent my search range.

One small correction: the hidden number is between 1 and n, so I could initialize left = 1 instead of 0.

Your code still works because 0 is simply an extra candidate that will eventually be eliminated.

Step 2: Continue while the search range is valid
while left <= right:


I continue searching as long as the left boundary does not cross the right boundary.

Step 3: Calculate the middle
mid = (left + right) // 2


I calculate the middle index using integer division.


Step 4: Check whether my guess is too high
if guess(mid) == -1:
    right = mid - 1


If guess(mid) returns -1, my guess is higher than the hidden number.

Therefore, I eliminate mid and everything greater than it.

I move right to mid - 1.

Step 5: Check whether my guess is too low
elif guess(mid) == 1:
    left = mid + 1


If guess(mid) returns 1, my guess is lower than the hidden number.

Therefore, I eliminate mid and everything smaller than it.

I move left to mid + 1.

Step 6: Return the correct answer
else:
    return mid


If neither condition is true, guess(mid) must be 0.

That means I found the hidden number, so I return mid.

4. Walkthrough
Suppose:
n = 10
hidden_number = 6


Initially:
left = 0
right = 10


Iteration 1
mid = (0 + 10) // 2
mid = 5


I guess 5.

Since 5 is lower than 6, guess(5) returns 1.

I update:
left = 6


Iteration 2
mid = (6 + 10) // 2
mid = 8


I guess 8.

Since 8 is higher than 6, guess(8) returns -1.

I update:
right = 7


Iteration 3
mid = (6 + 7) // 2
mid = 6


I guess 6.

Now guess(6) returns 0.

I return:
6


5. Complexities
Let n be the upper boundary of the search range.

Time Complexity:

Every iteration eliminates approximately half of the remaining numbers.

Therefore:

boxed{O(log n)}


Space Complexity:

I only use three variables: left, right, and mid.

Therefore:

boxed{O(1)}


6. Edge cases
1. Hidden number is 1: Binary search eventually reaches 1.
2. Hidden number is n: Binary search eventually reaches n.
3. n = 1: I guess 1 and immediately return it.
4. Hidden number is the middle: I return it immediately.

7. Mistakes
- I might move right to mid instead of mid - 1, causing the search range not to shrink properly.
- I might move left to mid instead of mid + 1.