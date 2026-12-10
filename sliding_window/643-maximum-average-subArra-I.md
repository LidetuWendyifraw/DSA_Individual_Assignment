643. maximum average sub-array easy:sliding window

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        current_sum = sum(nums[:k])
        max_sum = current_sum

        for i in range(k, len(nums)):

            current_sum += nums[i] - nums[i-k]

            max_sum = max(max_sum, current_sum)

        return max_sum / k
    
https://leetcode.com/problems/maximum-average-subarray-i/submissions/2214243374

1. The problem in my own words
This problem gives us an array of integers and an integer k. We need to find a consecutive subarray of length k that has the maximum average value.

We return the maximum average of that subarray.


2. Key idea / pattern
For this problem, I used the Fixed-Size Sliding Window technique.

The idea is to calculate the sum of the first k elements and then slide the window through the array without calculating the sum again from scratch.


3. Step-by-step approach
1. First, I calculate the sum of the first k elements using sum(nums[:k]).
2. I store this sum in current_sum and initialize max_sum with the same value.
3. I use a for loop starting from index k to traverse the remaining elements.
4. For every new element, I add it to current_sum and subtract the element that is leaving the window.
5. I update max_sum whenever I find a larger window sum.
6. Finally, I divide max_sum by k to get the maximum average.


4. Walkthrough
Let's take:
nums = [1, 12, -5, -6, 50, 3]k = 4



First, I calculate the sum of the first four elements:
current_sum = 1 + 12 - 5 - 6current_sum = 2max_sum = 2



Now I start sliding the window:
- First, I add 50 and remove 1. The new sum becomes 51. I update max_sum to 51.
- Next, I add 3 and remove 12. The new sum becomes 42. Since 42 is smaller than 51, I keep max_sum unchanged.
The maximum sum is 51.

Finally:
return 51 / 4
The answer is 12.75.


5. Complexities
- Time complexity: O(n) because we traverse the array once. The initial sum(nums[:k]) takes O(k), and the sliding window takes O(n-k).
- Space complexity: O(k) technically for the slice nums[:k], because Python creates a new list when slicing. The sliding window itself uses O(1) extra space.


6. Edge cases
- k = 1: [1, 5, 3] → 5.0.
- k equals the array length: [1, 2, 3], k = 3.
- All negative numbers: [-5, -2, -8].
- All elements are equal: [4, 4, 4, 4].
- Maximum average occurs at the beginning or end of the array.


7. Mistakes
I didn't encounter any mistakes in this solution.

One important observation is that instead of recalculating the sum of every window, I simply add the incoming element and subtract the outgoing element.