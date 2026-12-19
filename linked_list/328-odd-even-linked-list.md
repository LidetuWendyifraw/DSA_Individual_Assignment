
328. Odd Even Linked List: Medium (Linked List)

class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head or not head.next:
            return head

        odd = head
        even = head.next
        even_head = even

        while even and even.next:
            odd.next = even.next
            odd = odd.next

            even.next = odd.next
            even = even.next

        odd.next = even_head

        return head

https://leetcode.com/problems/odd-even-linked-list/submissions/2220747723

1. The problem in my own words

This problem gives me the head of a singly linked list. My task is to rearrange the nodes so that all nodes at odd positions come first, followed by all nodes at even positions.

2. Key idea / pattern

For this problem, I used Two Pointers to separate the linked list into odd-positioned and even-positioned nodes.

I used three pointers:
- odd to keep track of the current odd-positioned node.
- even to keep track of the current even-positioned node.
- even_head to preserve the starting point of the even-positioned nodes.
The main idea is to rearrange the existing connections instead of creating new linked lists or copying node values.

After separating the two groups, I connect the last odd node to the beginning of the even list.

3. Step-by-step approach
1. First, I checked whether the linked list is empty or contains only one node. If so, I returned the original head because no rearrangement is needed.
2. I initialized odd = head to point to the first node.
3. I initialized even = head.next to point to the second node.
4. I saved the beginning of the even list using even_head = even because I would need it later to connect both groups.
5. I used a while loop with the condition even and even.next to make sure there are enough nodes to continue rearranging.
6. Inside the loop:
   - I connected the current odd node to the next odd node using odd.next = even.next.
   - I moved the odd pointer forward using odd = odd.next.
   - I connected the current even node to the next even node using even.next = odd.next.
   - I moved the even pointer forward using even = even.next.
7. After the loop, I connected the last odd node to the beginning of the even list using odd.next = even_head.
8. Finally, I returned head.
4

. Walkthrough

Let's take:
head = [1, 2, 3, 4, 5]


Initially:
- odd = 1
- even = 2
- even_head = 2
First iteration:
odd.next = even.next


I connect node 1 to node 3.
odd = odd.next


Now odd = 3.
even.next = odd.next


I connect node 2 to node 4.
even = even.next


Now even = 4.

The two groups are now:
- Odd: 1 → 3
- Even: 2 → 4
Second iteration:

I repeat the same process.
- I connect node 3 to node 5.
- I move odd to node 5.
- I update node 4 to point to None.
- I move even to None.
Now the groups are:
- Odd: 1 → 3 → 5
- Even: 2 → 4
The loop stops because even is None.

Finally, I execute:
odd.next = even_head


This connects node 5 to node 2.

Final linked list:
[1, 3, 5, 2, 4]


5. Complexities

Time Complexity: O(n)


Space Complexity: O(1)


6. Edge cases
- When the linked list is empty, I return None.
- When the linked list contains only one node, I return the original head.
- When the linked list contains an even number of nodes, both groups contain the same number of nodes.
7. Mistakes and observations



The most important thing I understood was why I needed even_head. Since I keep moving the even pointer forward, I would lose the starting point of the even-positioned nodes if I didn't save it.