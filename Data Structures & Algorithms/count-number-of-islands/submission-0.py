class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num_islands = 0
        x = len(grid)
        y = len(grid[0])
        for i in range(x):
            for j in range(y):
                if grid[i][j] == "1":
                    num_islands += 1
                    self.visit_cell(grid, i, j)
        return num_islands

    def visit_cell(self, grid, x, y):
        if x < 0 or x >= len(grid) or y < 0 or y >= len(grid[0]):
            return
        if grid[x][y] == "0":
            return
        grid[x][y] = "0"
        for i in [-1, 1]:
            self.visit_cell(grid, x+i, y)
            self.visit_cell(grid, x, y+i)