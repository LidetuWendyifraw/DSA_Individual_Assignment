2390. Removing Stars From a String: Medium (String / Stack)

class Solution:
    def removeStars(self, s: str) -> str:
        stack=[]
        li=s.split()
        for i in s:

            if i=="*": 

                stack.pop()
            else:
                stack.append(i)

            
               
        return "".join(stack)
    
https://leetcode.com/problems/removing-stars-from-a-string/submissions/2220742560

1. The problem in my own words

This problem gives me a string containing lowercase letters and asterisks (*). Whenever I encounter an asterisk, I have to remove it together with the closest non-star character to its left.

2. Key idea / pattern

For this problem, I used a Stack to keep track of the characters that remain in the string.

The main idea is that whenever I encounter a normal character, I push it into the stack. Whenever I encounter *, I remove the last character from the stack using pop().


3. Step-by-step approach
1. I initialized an empty stack to store the characters that survive.
2. I looped through every character in the input string.
3. If the current character is *, I removed the most recently added character using stack.pop().
4. Otherwise, I appended the current character to the stack.
5. After processing all characters, I used "".join(stack) to convert the remaining characters into a string.
6. Finally, I returned the resulting string.


4. Walkthrough

Let's take:
s = "leet**cod*e"


I process the characters one by one:
- l → ['l']
- e → ['l', 'e']
- e → ['l', 'e', 'e']
- t → ['l', 'e', 'e', 't']
- * → Remove t → ['l', 'e', 'e']
- * → Remove e → ['l', 'e']
- c → ['l', 'e', 'c']
- o → ['l', 'e', 'c', 'o']
- d → ['l', 'e', 'c', 'o', 'd']
- * → Remove d → ['l', 'e', 'c', 'o']
- e → ['l', 'e', 'c', 'o', 'e']
Finally, "".join(stack) returns:
"lecoe"


5. Complexities

Time Complexity: O(n)
- I traverse the input string once, which takes O(n).
- Each append() and pop() operation takes O(1).
- The "".join(stack) operation takes O(n) because it creates a new string from the remaining characters.
Therefore, the overall time complexity is O(n).

Space Complexity: O(n)

In the worst case, the string contains no stars, meaning all characters will be stored in the stack.

Therefore, the space complexity is O(n).

6. Edge cases
- When the string contains no stars, such as "abc".
- When all characters are removed, such as "abc***".
- When the string is empty.

7. Mistakes

I initially created an unnecessary variable using li = s.split(), but I didn't actually use it in my solution. I can remove that line because I can directly iterate through the original string.