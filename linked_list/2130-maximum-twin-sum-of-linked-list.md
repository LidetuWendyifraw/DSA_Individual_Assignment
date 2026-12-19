2130. Maximum Twin Sum of a Linked List: Medium (Linked List / Two Pointers)

class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:

        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None
        current = slow

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        first = head
        second = prev

        maximum = 0

        while second:
            maximum = max(maximum, first.val + second.val)

            first = first.next
            second = second.next

        return maximum

https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/submissions/2220754147

1. The problem in my own words

This problem gives me the head of a singly linked list containing an even number of nodes.

My task is to find the maximum twin sum.

2. Key idea / pattern

For this problem, I combined three techniques:
- Slow and Fast Pointers to find the middle of the linked list.
- Linked List Reversal to reverse the second half.
- Two Pointers to calculate the twin sums.
The main idea is to find the middle, reverse the second half, and then compare corresponding nodes from both halves.

3. Step-by-step approach
1. I initialized slow and fast to head.
2. I used the slow and fast pointer technique to find the middle of the linked list. The slow pointer moves one step while the fast pointer moves two steps.
3. After finding the middle, I initialized prev = None and current = slow to start reversing the second half.
4. I reversed the second half using the same technique I used in LeetCode 206:
   - I saved the next node using next_node = current.next.
   - I reversed the connection using current.next = prev.
   - I moved prev forward.
   - I moved current forward.
5. After reversing, I initialized first = head and second = prev. Now both pointers can traverse the two halves simultaneously.
6. I initialized maximum = 0 to keep track of the largest twin sum.
7. I used a while loop that continues as long as second is not None.
8. Inside the loop, I calculated the twin sum using first.val + second.val and updated the maximum using Python's max() function.
9. I moved both pointers one step forward.
10. Finally, I returned maximum.


4. Walkthrough

Let's take:
head = [5, 4, 2, 1]


Step 1: Finding the middle

Initially:
- slow = 5
- fast = 5
After the first iteration:
- slow = 4
- fast = 2
After the second iteration:
- slow = 2
- fast = None
The loop stops, and slow points to node 2.

Step 2: Reversing the second half

The original linked list is:

5 → 4 → 2 → 1

I reverse the second half starting from node 2.

After reversing:

1 → 2 → None

Now:
- first points to node 5.
- second points to node 1.
Step 3: Calculating the twin sums

First iteration:

5 + 1 = 6

So:

maximum = 6

I move both pointers forward.

Second iteration:

4 + 2 = 6

The maximum remains 6.

Now second becomes None, so the loop stops.

Finally, I return:
6


5. Complexities

Time Complexity: O(n)
- Finding the middle takes O(n).
- Reversing the second half takes O(n).
- Calculating the twin sums takes O(n).


Space Complexity: O(1)

I only used a constant number of pointer variables and one variable to store the maximum twin sum.

I didn't create another linked list or use an additional data structure.


6. Edge cases
- When the linked list contains only two nodes, I calculate the sum of those two nodes.
- When the linked list contains an even number of nodes, I correctly divide it into two equal halves.
- When all twin sums are equal, I return that common value.

7. Mistakes
The most important part was understanding that I could reuse the linked list reversal technique from LeetCode 206 instead of creating another data structure.

I also learned that reversing the second half makes it possible to calculate twin sums by simply traversing both halves simultaneously.