1004. max-consecutive-ones-III medium: Sliding window

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        max_length = 0
        zeros = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                zeros += 1
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            max_length = max(max_length, i-left+1)
        return max_length

https://leetcode.com/problems/max-consecutive-ones-iii/submissions/2214252611

1. The problem in my own words
I need to find the longest contiguous subarray that contains at most k zeros.

I can flip up to k zeros into ones, so I need to find the maximum length of a window that contains no more than k zeros.


2. Key idea / pattern
I use the variable-size sliding window technique.

I expand the window when possible and shrink it whenever the number of zeros becomes greater than k.


3. Step-by-step approach
1. I initialize left = 0 to mark the beginning of my window.
2. I initialize zeros = 0 to count the zeros inside the window.
3. I initialize max_length = 0 to store the longest valid window.
4. I use i as the right boundary and move it through the array.
5. If nums[i] == 0, I increase zeros.
6. If zeros > k, I shrink the window:
   - If nums[left] == 0, I decrease zeros.
   - I move left one position forward.
7. I calculate the current window length using i - left + 1.
8. I update max_length whenever I find a longer valid window.
9. Finally, I return max_length.


4. Walkthrough
I use this example:

nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]  k = 2

I can flip at most two zeros.
- I expand the window until I encounter the third zero.
- Now zeros = 3, which is greater than k = 2.
- I move left forward until one zero leaves the window.
- Now zeros = 2, so the window becomes valid again.
- I continue expanding and updating max_length.
The longest valid window has a length of 6:
[0, 1, 1, 1, 1, 0]
I can flip both zeros, so the entire window becomes ones.


5. Complexities
Time Complexity: O(n)

I visit each element using the right pointer once. The left pointer also moves forward at most n times.

Even though I use a while loop inside the for loop, the total time complexity remains O(n).

Space Complexity: O(1)

I only use a few variables, regardless of the input size.


6. Edge cases
- If k = 0, I find the longest subarray containing only ones.
- If k is greater than or equal to the number of zeros, I can return the entire array length.
- If the array contains only ones, I return len(nums).
- If the array contains only zeros, the answer is min(k, len(nums)).


7. Mistakes
I need to use while instead of if when shrinking the window because removing just one element might not be enough to make the window valid.