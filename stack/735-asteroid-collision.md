735. Asteroid Collision: Medium (Array / Stack)


class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for asteroid in asteroids:
            survivor = True
            while stack and stack[-1] > 0 and asteroid < 0:
                if stack[-1] < abs(asteroid):
                    stack.pop()
                elif stack[-1] == abs(asteroid):
                    stack.pop()
                    survivor = False
                    break
                else:
                    survivor = False
                    break
            if survivor:
                stack.append(asteroid)
        return stack

https://leetcode.com/problems/asteroid-collision/submissions/2220738968


1. The problem in my own words

This problem gives me a list of asteroids represented by integers. The absolute value represents the size of an asteroid, while the sign represents its direction.


2. Key idea / pattern

For this problem, I used a Stack to simulate asteroid collisions.

The main idea is that a collision can only happen when the last asteroid in my stack is moving right (positive) and the current asteroid is moving left (negative).

3. Step-by-step approach
1. I initialized an empty stack to store the surviving asteroids.
2. I looped through every asteroid in the input list.
3. For each asteroid, I initially assumed that it would survive by setting survivor = True.
4. I used a while loop to check whether a collision could happen. This happens when the stack is not empty, the last asteroid in the stack is positive, and the current asteroid is negative.
5. Inside the while loop, I compared the sizes of the two asteroids using abs(asteroid).
6. I handled three possible situations:
   - If the asteroid in the stack is smaller, I removed it using stack.pop(). The current asteroid may still collide with another asteroid, so the while loop continues.
   - If both asteroids have the same size, I removed the previous asteroid, marked the current asteroid as destroyed using survivor = False, and stopped the loop.
   - If the asteroid in the stack is larger, I marked the current asteroid as destroyed and stopped the loop.
7. After the while loop, I checked whether survivor was still True. If it was, I appended the current asteroid to the stack.
8. Finally, I returned the stack containing all surviving asteroids.


4. Walkthrough

Let's take:
asteroids = [5, 10, -5]


- First asteroid: 5
  
  The stack is empty, so I append it.
  
  stack = [5]
- Second asteroid: 10
  
  Both asteroids are moving right, so there is no collision.
  
  stack = [5, 10]
- Third asteroid: -5
  
  Now I have a possible collision because 10 is positive and -5 is negative.
  
  I compare their sizes:
  
  10 > abs(-5)
  
  Therefore, the current asteroid -5 gets destroyed.
  
  I set survivor = False and break out of the while loop.
Final result:
[5, 10]


5. Complexities

Time Complexity: O(n)
- the total number of stack operations is proportional to the number of asteroids.
So, the overall time complexity is O(n).

Space Complexity: O(n)

 the space complexity is O(n).

6. Edge cases
- When all asteroids move in the same direction.
- When two asteroids have the same size but opposite directions.
- When the left-moving asteroid is larger.

7. Mistakes

I haven't encountered any mistakes in this solution.

The most important part I understood was that I shouldn't automatically append every asteroid to the stack. I first need to determine whether it survives all possible collisions.