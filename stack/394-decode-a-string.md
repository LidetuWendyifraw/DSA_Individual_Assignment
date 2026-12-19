394. Decode String: Medium (String / Stack)

class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        current_num = 0
        current_string = ""

        for char in s:

            if char.isdigit():
                current_num = current_num * 10 + int(char)

            elif char == "[":
                stack.append((current_string, current_num))
                current_string = ""
                current_num = 0

            elif char == "]":
                previous_string, repeat = stack.pop()
                current_string = previous_string + current_string * repeat

            else:
                current_string += char

        return current_string

https://leetcode.com/problems/decode-string/submissions/2220737620
 
1. The problem in my own words

This problem gives me an encoded string containing letters, numbers, and square brackets. The numbers indicate how many times the string inside the brackets should be repeated. My task is to decode the string and return the final result.


2. Key idea / pattern

For this problem, I used a Stack to keep track of previous strings and repetition numbers.

I also used two variables:
- current_num to keep track of the repetition number.
- current_string to build the decoded string.
The main idea is that whenever I encounter an opening bracket [, I save the current string and repetition number in the stack. Whenever I encounter a closing bracket ], I retrieve them and combine the previous string with the repeated current string.

3. Step-by-step approach
1. I initialized an empty stack to store previous strings and repetition numbers.
2. I initialized current_num = 0 to keep track of the repetition number.
3. I initialized current_string = "" to build the decoded string.
4. I looped through every character in the input string.
5. If the character is a digit, I updated current_num using current_num * 10 + int(char). This also handles numbers containing multiple digits.
6. If the character is [, I pushed the current string and repetition number into the stack as a tuple. Then I reset both variables.
7. If the character is ], I popped the previous string and repetition number from the stack and combined them with the current decoded string.
8. Otherwise, I added the character to current_string.
9. Finally, I returned current_string.


4. Walkthrough

Let's take:
s = "3[a2[c]]"


I process the string character by character.
- 3: I update current_num = 3.
- [: I push ("", 3) into the stack and reset my variables.
- a: I update current_string = "a".
- 2: I update current_num = 2.
- [: I push ("a", 2) into the stack and reset my variables.
- c: I update current_string = "c".
- ]: I pop ("a", 2) and calculate "a" + "c" * 2, which gives "acc".
- ]: I pop ("", 3) and calculate "" + "acc" * 3, which gives "accaccacc".
Finally, the function returns:
"accaccacc"


5. Complexities

Time Complexity: O(n + k)
- I traverse the input string once, which takes O(n).
- String concatenation and repetition create new strings and have additional costs.
- Here, k represents the length of the final decoded string.
Therefore, the complexity is O(n + k), where n is the input length and k is the decoded output length.

Space Complexity: O(n + k)
- The stack can store previous strings and repetition numbers, requiring up to O(n) space.
- The final decoded string requires O(k) space.
Therefore, the overall space complexity is O(n + k).

6. Edge cases
- When the input contains only letters.
- When the repetition number contains multiple digits.


7. Mistakes

I haven't encountered any mistakes in this solution. The important part was understanding how to use the stack to preserve previous strings and repetition numbers, especially when dealing with nested brackets.
