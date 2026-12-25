LeetCode 2336 — Smallest Number in Infinite Set (Medium)

class SmallestInfiniteSet:

    def __init__(self):
        self.current = 1
        self.added_back = []

    def popSmallest(self) -> int:
        if self.added_back:
            return heapq.heappop(self.added_back)

        smallest = self.current
        self.current += 1
        return smallest

    def addBack(self, num: int) -> None:
        if num < self.current and num not in self.added_back:
            heapq.heappush(self.added_back, num)

https://leetcode.com/problems/smallest-number-in-infinite-set/submissions/2224761148

1. Problem in my own words
I am given an infinite set of positive integers:
[1, 2, 3, 4, 5, 6, 7, ...]


I need to implement two operations:
- popSmallest(): Remove and return the smallest available number.
- addBack(num): Add a number back into the set if it was previously removed.
The challenge is that the set is infinite, so I cannot actually store every number.

Instead, I need to manage the numbers efficiently.
2. Key idea / pattern
I use a combination of:
- A variable (current) to track the next number that has never been removed.
- A min-heap (added_back) to store numbers that were removed and later added back.
The important idea is that I don't need to store numbers that are still untouched.

For example, if I keep removing the smallest numbers, they naturally come out in this order:
1, 2, 3, 4, 5, ...


I only need the heap when I add previously removed numbers back.
3. Step-by-step approach
Step 1: Initialize the class
def __init__(self):
    self.current = 1
    self.added_back = []


I initialize two variables.
- current = 1: The smallest number that has never been removed.
- added_back = []: A heap containing numbers that were previously removed and added back.
Step 2: Implement popSmallest()
def popSmallest(self) -> int:
    if self.added_back:
        return heapq.heappop(self.added_back)


First, I check whether my heap contains any numbers.

If it does, I remove and return the smallest number from the heap.

Why?

Because a number added back might be smaller than current.

For example:
current = 4
added_back = [2, 3]


The smallest available number is 2, not 4.

Since Python's heapq is a min-heap, heappop() automatically returns the smallest element.

Step 3: Handle the case where the heap is empty
smallest = self.current
self.current += 1
return smallest


If there are no numbers in the heap, I return current.

Then I increase current because that number has now been removed.

For example:

Initially:
current = 1


After calling popSmallest():
smallest = 1
current = 2


I return 1.

Step 4: Implement addBack(num)
def addBack(self, num: int) -> None:
    if num < self.current and num not in self.added_back:
        heapq.heappush(self.added_back, num)


I check two conditions.

First:
num < self.current


This means the number was already passed by current, so it might have been removed previously.

Second:
num not in self.added_back


This prevents adding the same number multiple times.

If both conditions are true, I insert the number into the heap.


4. Walkthrough
Let's follow these operations:
popSmallest()
popSmallest()
addBack(1)
popSmallest()
popSmallest()


Initially
current = 1
added_back = []


Operation 1: popSmallest()

The heap is empty.

I return 1 and increase current.
current = 2
added_back = []


Operation 2: popSmallest()

The heap is still empty.

I return 2 and increase current.
current = 3
added_back = []


Operation 3: addBack(1)

I check:
1 < 3


This is true.

I also check that 1 is not already in the heap.

Therefore, I add it back.
current = 3
added_back = [1]


Operation 4: popSmallest()

The heap is not empty.

I remove its smallest element:
heapq.heappop([1])


I return 1.
current = 3
added_back = []


Notice that current remains 3 because I removed the number from the heap, not from the untouched sequence.

Operation 5: popSmallest()

The heap is empty again.

I return current, which is 3.

Then:
current = 4
added_back = []


Final returned values:
[1, 2, 1, 3]


5. Complexities
Let k be the number of elements currently stored in added_back.

Time Complexity:
- __init__(): O(1).
- popSmallest():
  - Heap is not empty: O(k).
  - Heap is empty: O(1).
- addBack():
  - num not in self.added_back takes O(k) because a Python list search checks elements one by one.
  - heapq.heappush() takes O(log k).
Therefore, addBack() takes:
[
boxed{O(k)}
]

The membership check is the main performance limitation in this implementation.

Space Complexity:

The heap stores at most the number of distinct added-back elements.
boxed{O(k)}


6. Edge cases
1. Adding back a number that was never removed: I ignore it because num < current is false.
2. Adding the same number back twice: I avoid duplicates using the membership check.
3. Popping when the heap is empty: I return current and increase it.
4. Popping when the heap has elements: I return the smallest heap element without changing current.

7. Mistakes
- I might forget to increase current after returning it.
- I might increase current after removing an element from the heap, even though that number was already passed.