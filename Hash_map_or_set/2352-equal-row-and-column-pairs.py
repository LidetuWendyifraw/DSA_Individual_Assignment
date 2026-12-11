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