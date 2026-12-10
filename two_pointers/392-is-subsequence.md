392. Is subsequence easy Two pointers

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
         s_track=0
         t_track=0
         while s_track<len(s) and t_track<len(t):
            if s[s_track]==t[t_track]:
                s_track+=1
            t_track+=1

         return len(s)==s_track
        
https://leetcode.com/problems/is-subsequence/submissions/2214059542

1. The problem in my own words
This problem gives us two strings, s and t, and asks us to check whether s is a subsequence of t.

This means all characters in s must appear in t in the same order, but they don't have to be next to each other.


2. Key idea / pattern
For this problem, I used the Two Pointers technique.

I initialized two pointers:
- s_track: Tracks the current character in string s.
- t_track: Tracks the current character in string t.
The idea is to traverse both strings and move s_track only when we find a matching character.


3. Step-by-step approach
1. I initialize both pointers to zero.
2. I use a while loop that continues as long as neither pointer reaches the end of its string.
3. If the current characters match, I increment s_track to move to the next character in s.
4. I increment t_track in every iteration because we need to keep checking characters in t.
5. Finally, I compare the length of s with s_track. If they are equal, it means all characters in s were found in the correct order.


4. Walkthrough
Let's take:
s = "ace"t = "abcde"

Initially, both pointers are zero.
- a == a: Match, so I increment both pointers.
- c != b: No match, so I only increment t_track.
- c == c: Match, so I increment both pointers.
- e != d: No match, so I only increment t_track.
- e == e: Match, so I increment both pointers.
Now s_track = 3, which is equal to len(s).

Therefore, we return True.

5. Complexities
- Time complexity: O(n) where n is the length of t, because we traverse string t at most once.
- Space complexity: O(1) because we only use two pointer variables and don't create another data structure.

6. Edge cases
- Empty s: True, because an empty string is a subsequence of any string.
- Empty t with non-empty s: False.
- Both strings are equal: True.
- Characters exist in t but in the wrong order: False.
- s is longer than t: False.

7. Mistakes
I didn't encounter any mistakes in this solution. One important thing is that I only increment s_track when the characters match, while t_track moves in every iteration.

