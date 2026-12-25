LeetCode 875 — Koko Eating Bananas (Medium)

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)

        while left < right:
            mid = (left + right) // 2

            hours = sum((pile + mid - 1) // mid for pile in piles)

            if hours <= h:
                right = mid
            else:
                left = mid + 1

        return left
        
https://leetcode.com/problems/koko-eating-bananas/submissions/2224769350

1. Problem in my own words
I need to find the minimum eating speed that allows Koko to finish all bananas within h hours.

2. Key idea / pattern
I use binary search on the answer to find the minimum valid eating speed.

3. Step-by-step approach
1. I set the minimum speed to 1.
2. I set the maximum speed to max(piles).
3. I calculate the middle speed.
4. I calculate the total hours needed using ceiling division.
5. If the hours are within h, I search for a smaller speed.
6. Otherwise, I increase the speed.

4. Walkthrough
- mid is the eating speed I'm testing.
- (pile + mid - 1) // mid calculates the hours needed for one pile.
- sum() adds the hours for all piles.
- When left == right, I have found the minimum valid speed.

5. Complexities
- Time: O(nlog M), where n is the number of piles and M = max(piles).
- Space: O(1) auxiliary space.

6. Edge cases
- Only one pile.
- h is equal to the number of piles.
- The largest pile determines the required speed.

7. Mistakes
- I must use ceiling division because Koko cannot leave a partially eaten pile for another hour.
- I use right = mid, not mid - 1, because mid might be the correct minimum speed.