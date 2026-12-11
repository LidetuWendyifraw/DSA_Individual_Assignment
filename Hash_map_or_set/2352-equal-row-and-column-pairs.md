2352. equal-row-and-column-pairs: medium Hash map/set

class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:

        row_map = {}

        for row in grid:
            key = tuple(row)
            row_map[key] = row_map.get(key, 0) + 1

        count = 0
        n = len(grid)

        for col in range(n):
            column = tuple(grid[row][col] for row in range(n))

            count += row_map.get(column, 0)

        return count

https://leetcode.com/problems/equal-row-and-column-pairs/submissions/2214714454

1. The problem in my own words
I need to count how many pairs of rows and columns are equal in a square matrix.

A pair is equal when every element in a row matches the corresponding element in a column, in the same order.

One important detail is that duplicate rows and columns must be counted separately.

2. Key idea / pattern
I use the Hash Map (Dictionary) technique.

Instead of comparing every row with every column, I store all rows in a dictionary and use their values as keys.

Since lists cannot be used as dictionary keys in Python, I convert each row into a tuple.

Then I compare each column against the dictionary to find matching rows.


3. Step-by-step approach
1. I create an empty dictionary called row_map.
2. I loop through every row in the grid.
3. I convert each row into a tuple using tuple(row) because tuples are immutable and can be dictionary keys.
4. I use row_map.get(key, 0) + 1 to count how many times each row appears.
5. I initialize count = 0 to store the total number of equal row-column pairs.
6. I loop through every column using range(n).
7. I construct each column as a tuple:
   column = tuple(grid[row][col] for row in range(n))
8. I check whether that column exists in row_map.
9. If it exists, I add its frequency to count.
10. Finally, I return count.


4. Walkthrough
I use this example:
grid = [    [3, 2, 1],    [1, 7, 6],    [2, 7, 7]]
Step 1: Store the rows in the dictionary.
After converting each row into a tuple, my dictionary becomes:
row_map = {    (3, 2, 1): 1,    (1, 7, 6): 1,    (2, 7, 7): 1}
Each key represents a row, and its value represents how many times that row appears.

Step 2: Construct and check the columns.

First column:
(3, 1, 2)
It does not exist in row_map, so I add 0.
Second column:
(2, 7, 7)
It exists in row_map, so I add 1.
Third column:
(1, 6, 7)
It does not exist, so I add 0.
My final count is:
count = 1
Therefore, I return 1.


5. Complexities
Let n be the number of rows and columns in the square grid.

Time Complexity: O(n²)
- Building the row dictionary requires visiting all n² elements.
- Constructing all columns also requires visiting n² elements.
- Dictionary lookups take O(1) on average.
Therefore, the overall time complexity is O(n²) on average.

Space Complexity: O(n²)

I store up to n row tuples, each containing n elements.


6. Edge cases
- If all rows and columns are equal, I count every matching pair.
- If no row matches any column, I return 0.
- If duplicate rows exist, I count all their occurrences.
- If the grid contains only one element, I return 1.


7. Mistakes
One important detail is that I use:
key = tuple(row)
I cannot directly use a list as a dictionary key because lists are mutable and unhashable.

