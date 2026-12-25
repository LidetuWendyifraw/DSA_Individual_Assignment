LeetCode 2462 — Total Cost to Hire K Workers (Medium)

class Solution:
    def totalCost(self, costs: List[int], k: int, candidates: int) -> int:
        import heapq

        left = []
        right = []

        i, j = 0, len(costs) - 1

        for _ in range(candidates):
            if i <= j:
                heapq.heappush(left, costs[i])
                i += 1

            if i <= j:
                heapq.heappush(right, costs[j])
                j -= 1

        total = 0

        for _ in range(k):
            if not right or (left and left[0] <= right[0]):
                total += heapq.heappop(left)

                if i <= j:
                    heapq.heappush(left, costs[i])
                    i += 1
            else:
                total += heapq.heappop(right)

                if i <= j:
                    heapq.heappush(right, costs[j])
                    j -= 1

        return total

https://leetcode.com/problems/total-cost-to-hire-k-workers/submissions/2224762664

1. Problem in my own words
I am given an array costs, where each element represents the hiring cost of a worker.

I need to hire exactly k workers.

However, I cannot choose from the entire array every time. In each hiring session, I can only choose from:
- The first candidates workers.
- The last candidates workers.
I must hire the worker with the smallest cost among these available candidates.

If two workers have the same cost, I choose the one with the smaller original index.

My task is to return the total cost of hiring all k workers.
2. Key idea / pattern
I use Two Min-Heaps + Two Pointers.

The important idea is that I don't need to sort the entire array.

Instead, I maintain two separate min-heaps:
- left: Stores available candidates from the beginning of the array.
- right: Stores available candidates from the end of the array.
I also use two pointers:
- i: Tracks the next worker available from the left.
- j: Tracks the next worker available from the right.
During each hiring session, I compare the smallest elements of both heaps and hire the cheaper one.

If both costs are equal, I choose from the left heap because the left-side worker has the smaller original index.
3. Step-by-step approach
Step 1: Import heapq
import heapq


I use Python's heapq to maintain min-heaps.

A min-heap allows me to access and remove the smallest element efficiently.

Step 2: Initialize two heaps
left = []
right = []

i, j = 0, len(costs) - 1


I create two empty heaps.
- left stores candidates from the beginning.
- right stores candidates from the end.
- i starts at index 0.
- j starts at the last index.
Step 3: Fill the initial candidates
for _ in range(candidates):
    if i <= j:
        heapq.heappush(left, costs[i])
        i += 1

    if i <= j:
        heapq.heappush(right, costs[j])
        j -= 1


I initially fill both heaps with up to candidates workers.

First, I add a worker from the left.

Then, if there are still workers remaining, I add one from the right.

Why do I check i <= j?

Because the two pointers might meet or cross.

If that happens, there are no more workers to add.

This condition also prevents adding the same worker to both heaps when the remaining section is small.

Step 4: Initialize the total
total = 0


I use this variable to accumulate the hiring costs.

Step 5: Hire exactly k workers
for _ in range(k):


I repeat the hiring process exactly k times.

Step 6: Decide which heap has the smaller candidate
if not right or (left and left[0] <= right[0]):


This condition has two parts.

First:
not right


If the right heap is empty, I must hire from the left.

Second:
left and left[0] <= right[0]


If the left heap exists and its smallest element is less than or equal to the smallest element in the right heap, I hire from the left.

Notice that I use <=, not <.

This handles ties correctly by choosing the left-side worker when both costs are equal.

Step 7: Hire from the left heap
total += heapq.heappop(left)


I remove the smallest cost from the left heap and add it to the total.

Then:
if i <= j:
    heapq.heappush(left, costs[i])
    i += 1


If workers remain between the two pointers, I add the next worker from the left to refill the left candidate group.

Step 8: Otherwise, hire from the right heap
else:
    total += heapq.heappop(right)


If the right heap has the smaller candidate, I remove its smallest cost and add it to the total.

Then:
if i <= j:
    heapq.heappush(right, costs[j])
    j -= 1


I refill the right heap using the next available worker from the right.

Step 9: Return the total
return total


After hiring exactly k workers, I return the accumulated cost.
4. Walkthrough
Consider this example:
costs = [17, 12, 10, 2, 7, 2, 11, 20, 8]
k = 3
candidates = 4


Initially:
i = 0
j = 8


I fill the heaps by taking up to four workers from each side.

The left heap receives:
[17, 12, 10, 2]


The right heap receives:
[8, 20, 11, 2]


The next available positions are:
i = 4
j = 4


Hiring session 1

I compare the smallest elements:
left[0] = 2
right[0] = 2


They are equal.

Because my condition uses <=, I choose from the left.

I hire cost 2.
total = 2


Now the left heap has a vacancy, so I add costs[4], which is 7.

Hiring session 2

The smallest candidates are:
left[0] = 2
right[0] = 2


Again, I choose from the left.

I hire cost 2.
total = 4


Now i == j == 5, so I add costs[5], which is 2, to the left heap.

Hiring session 3

The smallest candidates are:
left[0] = 2
right[0] = 8


I choose from the left.

I hire cost 2.
total = 6


I have hired exactly three workers.

Final answer:
6


5. Complexities
Let:
- n = number of workers.
- c = candidates.
- k = number of workers to hire.
Time Complexity:

Initial heap construction:
- I insert at most 2 * candidates elements.
- Each insertion takes O(log c).
Therefore:

O(clog c)


Hiring process:
- I perform k hiring operations.
- Each operation removes one heap element and may insert one new element.
- Each heap operation takes O(log c).
Therefore:

O(klog c)


Overall:

boxed{O(clog c+klog c)}


Space Complexity:

The two heaps together store at most 2c elements.

Therefore:

boxed{O(c)}


6. Edge cases
1. Only one worker: I hire that worker if k = 1.
2. Candidates cover the entire array: The two heaps contain all workers without duplicating any worker.
3. Equal costs: I choose from the left heap because of <=.
4. Empty right heap: I automatically hire from the left.
5. Empty left heap: I hire from the right.
6. All workers hired: The pointers prevent adding workers that have already been considered.


7. Mistakes
- I might forget to check i <= j when initially filling the heaps, causing the same worker to enter both heaps.
- I might forget to refill the heap after hiring someone.
- I might use < instead of <=, which would not correctly prioritize the left-side worker when costs are equal.