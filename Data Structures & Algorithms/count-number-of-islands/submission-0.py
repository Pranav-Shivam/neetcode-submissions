class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        island = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    island = island + 1

                    self.dfs(grid, rows, r, cols, c)
        return island

    def dfs(self, grid, rows, r, cols, c):

        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":
            return

        grid[r][c] = "0"
        self.dfs(grid, rows, r + 1, cols, c)
        self.dfs(grid, rows, r - 1, cols, c)
        self.dfs(grid, rows, r, cols, c + 1)
        self.dfs(grid, rows, r, cols, c - 1)
