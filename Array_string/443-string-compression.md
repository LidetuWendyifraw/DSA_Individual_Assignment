443. Increasing-compression medium Array(String)


class Solution:
    def compress(self, chars: list[str]) -> int:
        i = 0
        write = 0
        while i < len(chars):
            count = 1
            current = chars[i]
            while i + 1 < len(chars) and chars[i] == chars[i + 1]:
                count += 1
                i += 1
            chars[write] = current
            write += 1
            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1
            i += 1


1. The problem in my own words
This problem gives us an array of characters and asks us to compress consecutive repeating characters.

If a character appears only once, we keep it as it is. If it appears multiple times, we write the character followed by its count.


2. Key idea / pattern
For this problem, I used Two Pointers.
- i: Used to traverse the original characters and count consecutive repetitions.
- write: Used to track where the compressed characters should be placed.
The idea is to read the characters using i and write the compressed result using write.


3. Step-by-step approach

1. I initialize i and write to zero.
2. I use a while loop to traverse the array.
3. For every character, I initialize count = 1 and store the current character.
4. I use another while loop to count consecutive occurrences of the same character.
5. After counting, I write the current character at the write position and increment write.
6. If the count is greater than one, I convert it into a string and write each digit into the array.
7. I continue until all characters have been processed.
One correction: Your code is missing the final return statement:
return write



4. Walkthrough
Let's take:
chars = ["a","a","b","b","c","c","c"]

Initially:
i = 0write = 0


Final compressed array:
["a","2","b","2","c","3","c"]

The important thing is that we only consider the first write positions as the compressed result.

Therefore:
return write  # 6



5. Complexities
- Time complexity: O(n) because we traverse the array and process each character once. Converting the count to a string also takes time proportional to the number of digits.
- Space complexity: O(1) auxiliary space because we modify the original array and only use a few variables. The count string uses temporary space, bounded by O(log n).

6. Edge cases



7. Mistakes
The main mistake in my implementation is that I forgot to return write at the end.
