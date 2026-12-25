LeetCode 162 — Find Peak Element (Medium)

class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[mid + 1]:
                right = mid
            else:
                left = mid + 1

        return left

https://leetcode.com/problems/find-peak-element/submissions/2224769682


1. Problem in my own words
I need to find an index where the element is greater than its neighbors.

2. Key idea / pattern
I use binary search to find a peak by checking the direction of the slope.

3. Step-by-step approach
1. I initialize left and right.
2. I calculate mid.
3. If nums[mid] > nums[mid + 1], I search the left half.
4. Otherwise, I search the right half.
5. I return left when the search finishes.

4. Walkthrough
- right = mid keeps mid as a possible peak.
- left = mid + 1 moves toward the increasing side.
- When left == right, that index is a peak.

5. Complexities
- Time: O(log n) — binary search halves the search space.
- Space: O(1) — only a few variables are used.

6. Edge cases
- An array with one element.
- A peak at the beginning.
- A peak at the end.
- Multiple peaks.

7. Mistakes
- I must use mid + 1 because I compare the middle element with its right neighbor.
- I use right = mid, not mid - 1, because mid could be the peak
        