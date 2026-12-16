class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        visited = [[False] * COLS for i in range(ROWS)]

        def dfs(i, j):

            if i == -1 or j == -1 or i == ROWS or j == COLS or visited[i][j] or grid[i][j] == "0":
                return

            visited[i][j] = True

            dfs(i-1, j)
            dfs(i+1, j)
            dfs(i, j-1)
            dfs(i, j+1)

        counter = 0

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1" and not visited[i][j]:
                    dfs(i,j)
                    counter += 1

        return counter