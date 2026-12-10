724. find-pivot-index easy: Prefix-sum

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left_sum = 0
        for i in range(len(nums)):
            right_sum = total - left_sum - nums[i]
            if left_sum == right_sum:
                return i
            left_sum += nums[i]
        return -1

https://leetcode.com/problems/find-pivot-index/submissions/2214261020

1. The problem in my own words
I need to find an index where the sum of all elements on the left side equals the sum of all elements on the right side.

The element at the pivot index is not included in either sum.

If I cannot find such an index, I return -1.


2. Key idea / pattern
I use the prefix sum technique.

Instead of calculating the left and right sums separately for every index, I calculate the total sum once and maintain a running left_sum.

I can calculate the right sum using:
right_sum = total - left_sum - nums[i]



3. Step-by-step approach
1. I calculate the total sum of the array using sum(nums).
2. I initialize left_sum = 0 because there are no elements before the first index.
3. I loop through every index.
4. For each index, I calculate the right sum by subtracting the left sum and current element from the total sum.
5. I compare left_sum and right_sum.
6. If they are equal, I return the current index.
7. If they are not equal, I add the current element to left_sum and continue.
8. If no pivot index exists, I return -1.


4. Walkthrough
I use this example:
nums = [1, 7, 3, 6, 5, 6]

First, I calculate:
total = 28left_sum = 0

Now I check each index:
- Index 0: right_sum = 28 - 0 - 1 = 27. Left is 0, right is 27. Not equal.
- Index 1: right_sum = 28 - 1 - 7 = 20. Left is 1, right is 20. Not equal.
- Index 2: right_sum = 28 - 8 - 3 = 17. Left is 8, right is 17. Not equal.
- Index 3: right_sum = 28 - 11 - 6 = 11. Left is 11, right is 11. Equal!
Therefore, I return: 3



5. Complexities
Time Complexity: O(n)
- sum(nums) takes O(n).
- The for loop takes O(n).
Therefore, the total time complexity is O(n).
Space Complexity: O(1)
I only use a few variables and don't create another list.


6. Edge cases
- If the array contains one element, I return index 0.
- If the pivot is the first index, the left sum is 0.
- If the pivot is the last index, the right sum is 0.
- If no index has equal left and right sums, I return -1.
- Negative numbers also work with this approach.


7. Mistakes
One important detail is that I calculate:
right_sum = total - left_sum - nums[i]
I subtract nums[i] because the pivot element itself must not be included in either the left sum or the right sum.