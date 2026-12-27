class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:

        
        ROWS, COLS = len(grid), len(grid[0])

        if grid[0][0] ==1 or grid[ROWS-1][COLS-1]:
            return -1

        from collections import deque

        q = deque()
        visited = set()

        q.append((0,0))
        visited.add((0,0))
        length = 1
        dimensions = [[0,1],[0,-1],[1,0],[-1,0],[1,1],[1,-1],[-1,1],[-1,-1]]

        while q:

            for i in range(len(q)):
                r,c = q.popleft()

                if (r< 0 or r>=ROWS or c<0 or c>=COLS  or grid[r][c]):
                    continue
                if r == ROWS-1 and c == COLS-1:
                    return length

                for dr, dc in dimensions:
                    if (r+dr,c+dc) not in visited:
                    
                        q.append((r+dr, c+dc))
                        visited.add((r+dr, c+dc))

            length += 1
        return -1
        