LeetCode 215 — Kth Largest Element in an Array (Medium)

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq

        return heapq.nlargest(k, nums)[-1]

https://leetcode.com/problems/kth-largest-element-in-an-array/submissions/2224758186

1. Problem in my own words
I am given an unsorted array of numbers and an integer k.

My task is to return the kth largest element.

For example:
nums = [3, 2, 1, 5, 6, 4]
k = 2


If I sort the numbers in descending order:
[6, 5, 4, 3, 2, 1]


The second largest element is 5.

I need to return 5.

Important: I am looking for the kth largest value, not the kth distinct value. Duplicate numbers count.

2. Key idea / pattern
I use Python's heapq.nlargest() function.
heapq.nlargest(k, nums)


This function returns the k largest elements from the array in descending order.

For example:
heapq.nlargest(2, [3, 2, 1, 5, 6, 4])


Returns:
[6, 5]


Since I need the kth largest element, I access:
[-1]


This gives me the last element of the returned list.


3. Step-by-step approach
Step 1: Import heapq
import heapq


I import Python's heap module, which provides functions for working with heaps.

Step 2: Get the k largest elements
heapq.nlargest(k, nums)


I ask Python to find the k largest elements.

For example:
nums = [3, 2, 1, 5, 6, 4]
k = 2


The result is:
[6, 5]


Step 3: Access the last element
return heapq.nlargest(k, nums)[-1]


The returned list is in descending order.

Index -1 accesses its last element, which is the kth largest.

Therefore, I return 5.


4. Walkthrough
Consider:
nums = [3, 2, 1, 5, 6, 4]
k = 2


First, I execute:
heapq.nlargest(2, nums)


Python returns:
[6, 5]


Then I execute:
[6, 5][-1]


Index -1 gives me:
5


Final answer:
5


5. Complexities
Let:
- n= number of elements in nums.
- k= number of largest elements I need.
Time Complexity:

heapq.nlargest(k, nums) generally uses a heap-based approach.

Its typical complexity is:

O(nlog k)


Accessing [-1] takes:

O(1)


Therefore, the overall typical time complexity is:

boxed{O(nlog k)}


Space Complexity:

nlargest() creates a result list containing k elements and uses heap storage proportional to k.

Therefore:

boxed{O(k)}


6. Edge cases
1. k = 1: I return the largest element.
2. k = len(nums): I return the smallest element.
3. Duplicate numbers: Duplicates count as separate positions.
4. Negative numbers: nlargest() handles negative values correctly.


7. Mistakes
- I might use [0] instead of [-1], which would return the largest element rather than the kth largest.
- I might forget that nlargest() returns a list, not a single number.
- I might assume duplicate values are ignored. They are not.