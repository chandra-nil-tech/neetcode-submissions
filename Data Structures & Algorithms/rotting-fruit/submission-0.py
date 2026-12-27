class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:


        m, n = len(grid), len(grid[0])

        q = deque()
        visit = set()
        fresh = 0

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2: 
                    q.append((r, c))
                    visit.add((r,c))
                elif grid[r][c] == 1:
                    fresh += 1

        dimensions = [[0,1],[1,0],[0,-1],[-1,0]]
        time = 0
        while fresh > 0 and q:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr,dc in dimensions:
                    dm, dn = r+dr, c+dc

                    if  0 <= dm < m and 0 <=dn < n and grid[dm][dn] == 1:
                        q.append((dm,dn))
                        grid[dm][dn] = 2
                        fresh -= 1

            time += 1
        print(grid)

        return time if fresh == 0 else -1







        