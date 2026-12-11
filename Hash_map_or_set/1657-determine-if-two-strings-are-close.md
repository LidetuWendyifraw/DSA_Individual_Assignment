1657. determine-if-two-strings-are-close: medium Hash map/set

from collections import Counter

class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:

        if len(word1) != len(word2):
            return False

        freq1 = Counter(word1)
        freq2 = Counter(word2)

        if set(freq1.keys()) != set(freq2.keys()):
            return False

        return sorted(freq1.values()) == sorted(freq2.values())

https://leetcode.com/problems/determine-if-two-strings-are-close/submissions/2214706146

1. The problem in my own words
I need to check whether two strings are close to each other.
Two strings are considered close if I can transform one into the other using two operations:
1. I can swap any two characters.
2. I can transform all occurrences of one existing character into another existing character, and vice versa.
To solve this, I need to check whether both strings have the same characters and the same collection of character frequencies.


2. Key idea / pattern
I use the Hash Map (Counter) technique, together with sets and sorting.

I need to check two important conditions:
- Both strings must contain exactly the same distinct characters.
- Both strings must have the same frequencies, regardless of which character has which frequency.
For example:
word1 = "cabbba"word2 = "abbccc"
Their frequencies are:
freq1 = {'c': 1, 'a': 2, 'b': 3}freq2 = {'a': 1, 'b': 2, 'c': 3}
The characters are the same, and their sorted frequencies are also the same:
[1, 2, 3] == [1, 2, 3]
Therefore, they are close strings.


3. Step-by-step approach
1. First, I compare the lengths of both strings. If they are different, I return False.
2. I use Counter to count the frequency of every character in both strings.
3. I compare the keys of both Counters using sets.
4. If the sets are different, I return False because both strings must contain exactly the same characters.
5. I sort the frequency values from both Counters.
6. I compare the sorted frequencies.
7. If they are equal, I return True; otherwise, I return False.


4. Walkthrough
I use this example:
word1 = "cabbba"word2 = "abbccc"
Step 1: Check lengths
len(word1) == len(word2)
Both lengths are 6, so I continue.
Step 2: Count character frequencies
freq1 = Counter(word1)freq2 = Counter(word2)
The results are:
freq1 = {'c': 1, 'a': 2, 'b': 3}freq2 = {'a': 1, 'b': 2, 'c': 3}
Step 3: Compare distinct characters
set(freq1.keys()) == set(freq2.keys())
Both sets contain {a, b, c}, so I continue.
Step 4: Compare sorted frequencies
sorted(freq1.values()) == sorted(freq2.values())
Both produce:
[1, 2, 3]
Therefore, I return:
True



5. Complexities
Let n be the length of the strings.

Time Complexity: O(n log n)
- Creating both Counters takes O(n) on average.
- Comparing the character sets takes O(n) in the worst case.
- Sorting the frequency values takes O(n log n).
Therefore, the overall time complexity is O(n log n).

Space Complexity: O(n)

I use two Counter dictionaries, and sorting creates additional lists containing the frequencies.


6. Edge cases
- If the strings have different lengths, I return False.
- If both strings are identical, I return True.
- If both strings contain different characters, I return False.
- If both strings contain the same characters but different frequency collections, I return False.
- If both strings are empty, I return True.


7. Mistakes
One important detail is that I compare the sorted frequency values, not the original frequency dictionaries.
sorted(freq1.values()) == sorted(freq2.values())
This is necessary because the frequencies do not need to belong to the same characters.