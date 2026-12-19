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