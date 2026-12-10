1493. longest subarray of 1's after deleting oene element  Medium: Sliding window

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:

        left = 0
        maximum = 0
        zero = 0

        for i in range(len(nums)):

            if nums[i] == 0:
                zero += 1

            while zero > 1:

                if nums[left] == 0:
                    zero -= 1

                left += 1

            maximum = max(maximum, i-left+1)

        return maximum - 1
    
https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/submissions/2214254933

1. The problem in my own words


I need to find the longest subarray containing only ones after deleting exactly one element from the array.

This means I can have at most one zero in my window, because I can delete that zero to make the remaining elements all ones.


2. Key idea / pattern
I use the variable-size sliding window technique.

The idea is similar to the previous problem, but this time I allow only one zero in my window.

After finding the longest valid window, I subtract 1 because I must delete exactly one element.


3. Step-by-step approach
1. I initialize left = 0 to mark the beginning of my window.
2. I initialize maximum = 0 to store the longest window.
3. I initialize zero = 0 to count zeros inside the window.
4. I move i through the array using a for loop.
5. If nums[i] == 0, I increase zero.
6. If zero > 1, I shrink the window:
   - If nums[left] == 0, I decrease zero.
   - I move left forward.
7. I calculate the current window length using i - left + 1.
8. I update maximum if I find a longer window.
9. Finally, I return maximum - 1 because I must delete exactly one element.


4. Walkthrough
I use this example:
nums = [1, 1, 0, 1, 1, 1]

Initially, I have left = 0, zero = 0, and maximum = 0.
- I visit the first two ones. The window length becomes 2.
- I encounter 0, so zero = 1. The window length becomes 3.
- I continue through the next three ones. The window length becomes 6.
- I have only one zero, so I don't need to shrink the window.
At the end:
maximum = 6return maximum - 1
The answer is 5, because I delete the zero and keep five ones.


5. Complexities
Time Complexity: O(n)

The right pointer visits each element once, and the left pointer moves forward at most n times.

Space Complexity: O(1)

I only use a few variables.

6. Edge cases
- [1, 1, 1, 1] → 3, because I must delete one element.
- [0, 0, 0] → 0, because deleting one element still leaves zeros.
- [1, 0, 1] → 2, because I delete the zero.
- [1] → 0, because I must delete the only element.


7. Mistakes
My implementation is correct.

One important detail is:
return maximum - 1
I subtract one because the problem requires deleting exactly one element, even when the entire array contains only ones.