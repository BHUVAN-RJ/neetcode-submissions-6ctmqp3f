'''
preimter - 4
1. go frmo left to right until I find the first land
2. dfs on the land tilll all lands are captured
2.5 dfs also adds perimierter. but be sure to add it correctly - + 1 or no +1 if its connected

'''

class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        island = set()

        def dfs(i, j):
            if i >= ROWS or i < 0 or j >= COLS or j < 0 or grid[i][j] == 0:
                return 1
            
            if (i, j) in island:
                return 0
            else:
                island.add((i,j))

            cur = dfs(i - 1, j) + dfs(i + 1, j) + dfs(i, j - 1) + dfs(i, j + 1)
            return cur

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    return dfs(i, j)

    
        