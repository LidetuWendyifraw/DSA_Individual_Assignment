
2095. Delete the Middle Node of a Linked List: Medium (Linked List / Two Pointers)

class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head.next is None:
            return None

        slow = head
        fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        prev.next = slow.next

        return head

https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/submissions/2220746258

1. The problem in my own words

This problem gives me the head of a singly linked list. My task is to delete the middle node of the linked list and return the updated head.
If the linked list contains an even number of nodes, I have to delete the second middle node.
If the linked list contains only one node, I return None because deleting the only node leaves an empty linked list.

2. Key idea / pattern

For this problem, I used the Slow and Fast Pointers (Two Pointers) technique.

The main idea is to use two pointers moving at different speeds:
- slow moves one node at a time.
- fast moves two nodes at a time.
By the time fast reaches the end of the linked list, slow will be pointing to the middle node.


3. Step-by-step approach
1. First, I checked whether the linked list contains only one node using if head.next is None. If it does, I return None.
2. I initialized both slow and fast to head.
3. I initialized prev = None to keep track of the node before the middle node.
4. I used a while loop with the condition fast and fast.next.
5. Inside the loop:
   - I assigned prev = slow to preserve the node before the current slow pointer.
   - I moved slow one step forward using slow = slow.next.
   - I moved fast two steps forward using fast = fast.next.next.
6. When the loop finishes, slow points to the middle node, while prev points to the node immediately before it.
7. I deleted the middle node by connecting prev.next to slow.next.
8. Finally, I returned head.


4. Walkthrough

Let's take the following linked list:
head = [1, 2, 3, 4, 5]


Initially:
- slow = 1
- fast = 1
- prev = None
First iteration:
- prev = 1
- slow = 2
- fast = 3
Second iteration:
- prev = 2
- slow = 3
- fast = 5
Now fast.next is None, so the loop stops.

At this point:
- prev points to node 2.
- slow points to node 3, which is the middle node.
- slow.next points to node 4.
Now I execute:
prev.next = slow.next


This changes the connection from:

1 → 2 → 3 → 4 → 5

To:

1 → 2 → 4 → 5

Finally, I return head.

5. Complexities

Time Complexity: O(n)
- I traverse the linked list using the slow and fast pointers.
- The fast pointer moves two steps at a time, but the traversal is still proportional to the number of nodes.
- Updating the pointer to delete the middle node takes O(1).
Therefore, the overall time complexity is O(n).

Space Complexity: O(1)

I only used three pointer variables: slow, fast, and prev.

I didn't create another linked list or use any additional data structure.

Therefore, the space complexity is O(1).

6. Edge cases
- When the linked list contains only one node, I return None.
- When the linked list contains two nodes, I delete the second node.
- When the linked list contains an odd number of nodes, I delete the exact middle node.
- When the linked list contains an even number of nodes, I delete the second middle node.

7. Mistakes

I haven't encountered any mistakes in this solution.
