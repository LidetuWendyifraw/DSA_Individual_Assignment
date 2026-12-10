933. number of recent calls easy: Queue

from collections import deque

class RecentCounter:

    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)

        while self.q[0] < t - 3000:
            self.q.popleft()

        return len(self.q)

# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)


https://leetcode.com/problems/number-of-recent-calls/submissions/2214075687

1. The problem in my own words

This problem asks us to implement a class that keeps track of recent requests.

Whenever we receive a new timestamp t, we need to count how many requests happened within the last 3000 milliseconds, including the current request.

We also need to remove timestamps that are outside this time range.


2. Key idea / pattern
For this problem, I used the Queue (FIFO) data structure.

I used a queue to store the timestamps because they arrive in increasing order.

The oldest timestamp is always at the front, which makes it easy to remove requests that are no longer within the valid time range.


3. Step-by-step approach
1. First, I initialize an empty queue using deque().
2. Whenever ping(t) is called, I append the new timestamp to the queue.
3. I use a while loop to check whether the oldest timestamp is smaller than t - 3000.
4. If it is outside the valid time range, I remove it using popleft().
5. I repeat this process until all remaining timestamps are within the valid range.
6. Finally, I return the length of the queue because it represents the number of recent requests.


4. Walkthrough
Let's take:
ping(1)ping(100)ping(3001)ping(3002)



Initially, the queue is empty.
- When ping(1) is called, I add 1. The queue becomes [1], so I return 1.
- When ping(100) is called, I add 100. The queue becomes [1, 100], so I return 2.
- When ping(3001) is called, I add 3001. The valid range is [1, 3001]. All timestamps are valid, so I return 3.
- When ping(3002) is called, I add 3002. The valid range is [2, 3002]. Since 1 is outside this range, I remove it. The queue becomes [100, 3001, 3002], so I return 3.


5. Complexities
- Time complexity: O(1) amortized because each timestamp is added once and removed at most once. Although the while loop can remove multiple elements in one call, the total work across all calls is linear.
- Space complexity: O(n) because we store timestamps in the queue. In the worst case, all timestamps may remain within the valid time range.


6. Edge cases
- First request: ping(1) → 1.
- Multiple requests within 3000 milliseconds.
- Requests exactly 3000 milliseconds apart.
- Requests outside the valid time range.
- Multiple old timestamps that need to be removed.


7. Mistakes
I didn't encounter any mistakes in this solution.

One important observation is that I used < instead of <= in the condition:
while self.q[0] < t - 3000:
This is because the problem includes the lower boundary of the time interval. Therefore, a timestamp equal to t - 3000 must remain in the queue.

