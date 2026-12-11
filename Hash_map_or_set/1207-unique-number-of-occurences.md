1207. unique-number-of-occurences easy: Hash map/ set

from collections import Counter
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        checker=Counter(arr)
        freq=[]
        for v in checker.values():
            if v not in freq:
               
                freq.append(v)
            else:
                return False
        return True
        
https://leetcode.com/problems/unique-number-of-occurrences/submissions/2214704395

1. The problem in my own words
I need to check whether every distinct number in the array occurs a unique number of times.

In other words, no two different numbers should have the same frequency.


2. Key idea / pattern
I use the Hash Map (Counter) technique and a list to track frequencies.

Counter(arr) counts how many times each number appears in the array.

Then I check whether each frequency has already appeared in my freq list.


3. Step-by-step approach
1. I use Counter(arr) to count the occurrences of each number.
2. I initialize an empty list called freq to store the frequencies I have already seen.
3. I loop through the values of the Counter using checker.values().
4. If the current frequency is not in freq, I append it.
5. If the frequency already exists in freq, I return False because two different numbers have the same occurrence count.
6. If the loop finishes without finding duplicate frequencies, I return True.


4. Walkthrough
I use this example:
arr = [1, 2, 2, 1, 1, 3]
First, I count the occurrences:
checker = Counter(arr)
The result is:
{1: 3, 2: 2, 3: 1}
Now I check the frequencies:
- Number 1 appears 3 times. freq = [3].
- Number 2 appears 2 times. freq = [3, 2].
- Number 3 appears 1 time. freq = [3, 2, 1].
No frequency is repeated, so I return:
True

5. Complexities
Time Complexity: O(n²)
- Creating the Counter takes O(n) on average.
- Looping through the frequencies takes O(n).
- Checking v not in freq takes O(n) in the worst case because freq is a list.
Therefore, the overall worst-case time complexity is O(n²).
Space Complexity: O(n)
I use the Counter dictionary and the freq list to store frequencies.


6. Edge cases
- If the array contains only one distinct number, I return True.
- If the array is empty, I return True because there are no repeated frequencies.
- If two different numbers have the same frequency, I return False.
- If every number appears a different number of times, I return True.

7. Mistakes
My logic is correct, but I can optimize the membership check by using a set instead of a list.