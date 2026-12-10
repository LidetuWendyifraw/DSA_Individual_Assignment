1456. maximum-number-of-vowels-in-substring-of-given-length  medium: Sliding window

class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        vowels = "aeiou"

        count = 0

        for i in range(k):
            if s[i] in vowels:
                count += 1

        maxim = count

        for i in range(k, len(s)):

            if s[i] in vowels:
                count += 1

            if s[i-k] in vowels:
                count -= 1

            maxim = max(maxim, count)

        return maxim

https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/submissions/2214245738

1. The problem in my own words
I need to find the maximum number of vowels (a, e, i, o, u) in any substring of length k.
2. Key idea / pattern
I use the fixed-size sliding window technique.

Instead of checking every substring separately, I calculate the number of vowels in the first window and then slide the window one position at a time.


3. Step-by-step approach
1. I store all vowels in a string called vowels.
2. I initialize count = 0 to count the vowels in the current window.
3. I loop through the first k characters and count the vowels.
4. I store that count in maxim because it is the maximum so far.
5. I start another loop from index k:
   - If the new character is a vowel, I increase count.
   - If the character leaving the window is a vowel, I decrease count.
   - I update maxim if the current window has more vowels.
6. Finally, I return maxim.


4. Walkthrough
Let's use:
s = "abciiidef"k = 3



First window: "abc"
- a is a vowel, so count = 1.
- b and c are not vowels.
Therefore, maxim = 1.

Now I slide the window:
- "bci": i enters, so count becomes 2. a leaves, so count becomes 1.
- "cii": i enters, so count becomes 2. b leaves, count stays 2.
- "iii": i enters, so count becomes 3. c leaves, count stays 3.
The maximum number of vowels is 3.


5. Complexities
Time Complexity: O(n)

I visit each character at most once during the two loops.

Space Complexity: O(1)

I only use a few variables, and the vowel string has a fixed size.


6. Edge cases
- If k == 1, I check each character individually.
- If the string contains no vowels, I return 0.
- If k == len(s), I count the vowels in the entire string.

7. mistakes

using different loops to traverse the substring length and cheking the vowels, that was one of the beginner mistake I made in this problem.

