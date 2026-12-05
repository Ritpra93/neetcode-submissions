class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #1 represent land
        #0 represents water
        #count and return the number of islands
        #adjacent or vertical
        #all edges are water
        num_islands = 0
        queue = deque()
        rows = len(grid)
        cols = len(grid[0])
        directions = ([0,1], [0, -1], [1,0], [-1,0])
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1':
                    num_islands +=1
                    grid[i][j] = "0"
                    queue.append((i,j))
                    while queue:
                        r, c= queue.popleft()
                        for dr, dc in directions:
                            new_r, new_c = r + dr, c + dc
                            if(0 <= new_r < len(grid) and 
                             0<= new_c< len(grid[0]) and grid[new_r][new_c] == '1'):
                                grid[new_r][new_c] = '0'
                                queue.append((new_r, new_c))
        return num_islands

       

                        
       


        