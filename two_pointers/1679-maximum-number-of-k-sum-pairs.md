1679. maximum number of of k-sum pairs medium: Two pinters

from typing import List
class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        nums.sort()

        left = 0
        right = len(nums) - 1
        count = 0

        while left < right:
            total = nums[left] + nums[right]

            if total < k:
                left += 1

            elif total > k:
                right -= 1

            else:
                count += 1
                left += 1
                right -= 1

        return count

https://leetcode.com/problems/max-number-of-k-sum-pairs/submissions/2214066870

1. The problem in my own words
This problem gives us an array of integers and a target value k. We need to find the maximum number of pairs whose sum is equal to k.
Each element can only be used once, meaning after using two numbers to form a pair, we cannot use them again.

2. Key idea / pattern
For this problem, I used Sorting + Two Pointers.

I first sort the array so that I can use two pointers to find pairs efficiently.
- left: Starts from the beginning of the sorted array.
- right: Starts from the end of the sorted array.


3. Step-by-step approach
1. First, I sort the array in ascending order.
2. I initialize two pointers at opposite ends of the array.
3. I initialize count to keep track of the number of valid pairs.
4. I calculate the sum of the elements at both pointers.
5. If the sum is smaller than k, I move left forward to get a larger value.
6. If the sum is greater than k, I move right backward to get a smaller value.
7. If the sum equals k, I increase count and move both pointers because both elements have been used.
8. I continue until the pointers meet and return count.


4. Walkthrough
Let's take:
nums = [1, 2, 3, 4]k = 5

After sorting, the array remains the same.

Initially, left = 0, right = 3, and count = 0.
- First, 1 + 4 = 5. Since the sum equals k, I increase count to 1 and move both pointers.
- Next, 2 + 3 = 5. Again, I increase count to 2 and move both pointers.
The pointers meet, so the loop ends.

Finally, we return 2.

5. Complexities
- Time complexity: O(n log n) because sorting takes O(n log n), while traversing the array using two pointers takes O(n).
- Space complexity: Python's sort() modifies the original list in-place, but its sorting implementation can use O(n) auxiliary space in the worst case.

6. Edge cases
- Empty array: [].
- Array with only one element: [5].
- No possible pairs: [1, 2, 3], k = 10.
- Multiple duplicate values: [3, 3, 3, 3], k = 6.
- All elements form valid pairs: [1, 2, 3, 4], k = 5.


7. Mistakes
I didn't encounter any mistakes in this solution.