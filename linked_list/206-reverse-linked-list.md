206. Reverse Linked List: Easy (Linked List)

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        prev = None
        current = head

        while current:
            next_node = current.next

            current.next = prev

            prev = current
            current = next_node

        return prev

https://leetcode.com/problems/reverse-linked-list/submissions/2220751161    

1. The problem in my own words

This problem gives me the head of a singly linked list. My task is to reverse the direction of all the nodes and return the new head of the reversed linked list.


2. Key idea / pattern

For this problem, I used Three Pointers to reverse the linked list iteratively.

I used three variables:
- prev to keep track of the previous node.
- current to keep track of the node I am currently processing.
- next_node to temporarily save the next node before changing the connection.
The main idea is to change the direction of each node's next pointer so that it points backward instead of forward.

3. Step-by-step approach
1. I initialized prev = None because the original first node will become the last node, and its next pointer should eventually point to None.
2. I initialized current = head to start traversing the linked list.
3. I used a while loop that continues as long as current is not None.
4. Inside the loop:
   - I saved the next node using next_node = current.next because I don't want to lose access to the remaining linked list.
   - I reversed the current connection using current.next = prev.
   - I moved prev forward using prev = current.
   - I moved current forward using current = next_node.
5. I repeated this process until current became None.
6. Finally, I returned prev because it now points to the new head of the reversed linked list.

4. Walkthrough

Let's take:
head = [1, 2, 3]


Initially:
- prev = None
- current = 1
First iteration:

I save the next node:

next_node = 2

I reverse the connection:

1 → None

Then I move the pointers:
- prev = 1
- current = 2
Second iteration:

I save the next node:

next_node = 3

I reverse the connection:

2 → 1 → None

Then I move the pointers:
- prev = 2
- current = 3
Third iteration:

I save the next node:

next_node = None

I reverse the connection:

3 → 2 → 1 → None

Then I move the pointers:
- prev = 3
- current = None
Now the loop stops because current is None.

Finally, I return prev, which points to node 3, the new head.

Final result:
[3, 2, 1]


5. Complexities

Time Complexity: O(n)
- I traverse every node in the linked list exactly once.
- Each iteration performs a constant number of pointer operations.


Space Complexity: O(1)

I only used three pointer variables: prev, current, and next_node.

I didn't create another linked list or use any additional data structure.


6. Edge cases

- When the linked list is empty, I return None.
- When the linked list contains only one node, I return the same node.
- When the linked list contains two nodes, I reverse their connection.
- When the linked list contains multiple nodes, I reverse all their connections.
7. Mistakes
Before reversing the current node's connection, I must save the next node. Otherwise, when I execute current.next = prev, I lose access to the remaining nodes in the original linked list.