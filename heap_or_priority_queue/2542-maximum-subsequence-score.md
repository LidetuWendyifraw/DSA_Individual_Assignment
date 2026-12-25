LeetCode 2542 — Maximum Subsequence Score (Medium)

class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        import heapq

        pairs = sorted(zip(nums2, nums1), reverse=True)

        min_heap = []
        total = 0
        result = 0

        for n2, n1 in pairs:
            heapq.heappush(min_heap, n1)
            total += n1

            if len(min_heap) > k:
                total -= heapq.heappop(min_heap)

            if len(min_heap) == k:
                result = max(result, total * n2)

        return result

https://leetcode.com/problems/maximum-subsequence-score/submissions/2224764884

1. Problem in my own words
I am given two arrays, nums1 and nums2, with the same length.

I need to choose exactly k pairs of elements using the same indices from both arrays.

I need to choose three matching pairs to maximize the score.

2. Key idea / pattern
I use Sorting + Greedy + Min-Heap.

The most important observation is that the minimum value in the selected nums2 elements determines the multiplier for the entire score.

So I sort the pairs by nums2 in descending order.
pairs = sorted(zip(nums2, nums1), reverse=True)


After sorting, when I reach a particular nums2 value, every pair I have already visited has a nums2 value greater than or equal to it.

Therefore, the current n2 can serve as the minimum multiplier for a group of selected pairs.

Now I need to choose the largest possible sum of k corresponding nums1 values.

I use a min-heap to keep the largest k values encountered so far.


This keeps the k largest nums1 values.

3. Step-by-step approach
Step 1: Import heapq
import heapq


I use a min-heap to maintain the best k values from nums1.

Step 2: Pair and sort the arrays
pairs = sorted(zip(nums2, nums1), reverse=True)


First, zip() combines elements at matching indices.

For example:
nums1 = [1, 3, 3, 2]
nums2 = [2, 1, 3, 4]


The pairs become:
[(2, 1), (1, 3), (3, 3), (4, 2)]


Each pair is arranged as:
(nums2_value, nums1_value)


Then sorted(..., reverse=True) sorts the pairs in descending lexicographical order.

That means it primarily sorts by nums2.

Step 3: Initialize variables
min_heap = []
total = 0
result = 0


- min_heap: Stores the selected nums1 values.
- total: Stores their sum.
- result: Stores the maximum score found so far.
Step 4: Iterate through the sorted pairs
for n2, n1 in pairs:


I process the pairs from the largest nums2 value to the smallest.

Remember:
- n2 is the current multiplier candidate.
- n1 is the corresponding value that contributes to the sum.
Step 5: Add the current nums1 value
heapq.heappush(min_heap, n1)
total += n1


I insert n1 into the min-heap and increase the running sum.

Step 6: Remove the smallest value if I have more than k elements
if len(min_heap) > k:
    total -= heapq.heappop(min_heap)



Step 7: Calculate the score when I have exactly k elements
if len(min_heap) == k:
    result = max(result, total * n2)


Once the heap contains exactly k elements, I have a valid selection.



Step 8: Return the maximum score
return result


After checking every possible multiplier candidate, I return the maximum score.

4. Walkthrough
Consider:
nums1 = [1, 3, 3, 2]
nums2 = [2, 1, 3, 4]
k = 3


First, I pair and sort:
pairs = [
    (4, 2),
    (3, 3),
    (2, 1),
    (1, 3)
]


Initially:
min_heap = []
total = 0
result = 0


Iteration 1: (4, 2)

I add 2.
min_heap = [2]
total = 2


I have fewer than three elements, so I cannot calculate a valid score yet.

Iteration 2: (3, 3)

I add 3.
min_heap = [2, 3]
total = 5


I still have fewer than three elements.

Iteration 3: (2, 1)

I add 1.
min_heap = [1, 3, 2]
total = 6


Now I have exactly three elements.

I calculate:

6 times 2 = 12


Therefore:
result = 12


Iteration 4: (1, 3)

I add 3.
min_heap = [1, 3, 2, 3]
total = 9


Now I have four elements, but I only need three.

I remove the smallest element, which is 1.
min_heap = [2, 3, 3]
total = 8


I calculate:

8 times 1 = 8


I compare it with the previous result:
result = max(12, 8)


The result remains 12.

Final answer:
12


5. Complexities
Let n be the length of the arrays.

Time Complexity:
- zip(nums2, nums1): O(n).
- sorted(...): O(nlog n).
- Heap insertion: O(log k) per iteration.
- Heap removal: O(log k) when the heap exceeds k.
- The loop runs n times.
Therefore:

boxed{O(nlog n+nlog k)}


Since k leq n, this simplifies to:

boxed{O(nlog n)}


Space Complexity:
- pairs: O(n).
- min_heap: O(k).
Therefore:

boxed{O(n)}


6. Edge cases
1. k = 1: I choose the pair that produces the largest individual product.
2. k = len(nums1): I must select every pair, so the minimum nums2 determines the multiplier.
3. Duplicate values: The heap handles duplicate nums1 values correctly.
4. Negative values: The problem allows negative nums1 values, so I must maintain the largest k values rather than assuming every value is positive. The greedy method still works.
5. Equal nums2 values: Sorting can process equal multipliers in either order without changing the correctness of the maximum score.

7. Mistakes
- I might sort by nums1 instead of nums2, even though nums2 determines the minimum multiplier.
- I might use a max-heap instead of a min-heap, making it harder to remove the smallest selected value.
- I might forget to subtract the removed value from total.