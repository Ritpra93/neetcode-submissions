class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        fresh = 0
        time = 0
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        q = deque()                                   # new
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:                   # new
                    q.append((r, c))
        while fresh > 0:
            if not q:                                 # nothing left to spre
                return -1
            for i in range(len(q)):                   # one minute's oranges
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < rows and 0 <= nc < cols
                            and grid[nr][nc] == 1):
                        grid[nr][nc] = 2              # 2 right away
                        q.append((nr, nc))
                        fresh -= 1
            time += 1
        return time
    '''
        # 0 = empty cell
        #1 = fresh fruit
        #2 = rotten fruit
        #horizontal or vertical, probably a graph problem
        #minutes elapse until no fresh fruit
        #rows = len(grid)
        #columns = len(grid[0])
        #should find where rotten fruit is first?
        #loop through grid first to find rotten fruit, make that starting point
        #there is a case where rotten fruit is in the middle and then you get -1
        #multi source bfs question, know bfs!!!
        #algorithm explained initialize a queue with positions of all   rotten oranges
        #count total number of fresh oranges
        #while the queue is not empty and fresh oranges exist
    #process all nodes in the queue 
    #check 4 neighbors
    #for each rotten orange -> check 4 neighbors
    #make rotten decrease amount
#add to queue 
    #increment time, if fresh count 0, return time, or return -1 since some oranges never rot, middle 2 case
    #remember there can be more than one rotten orange

    queue = collections.deque() # all bfs problems have queue
    fresh = 0
    time = 0
    for rows in range(len(grid)):
        for columns in range(len(grid[0])):
            if grid[r][c] == 1:
                fresh += 1
            if grid[r][c] == 2:
                q.append((r,c))
    directions = [[0,1], [0,-1], [1,0], [-1,0]] #remember horizontal and vertical
    #now run bfs
    while fresh > 0 and q:
        length = len(q)
        #you loop on queue
        for i in range(length):
            rows, column = queue.popleft() #gives oldest, you do this for bfs
            for dr, dc in directions:
                row, col = rows + dr, column + dc
                #bounds checking
                if (row in range(len(grid))
                    and col in range(len(grid[0])
                    and grid[row][col] == 1)):
                    grid[row][col] = 2
                    queue.append((row, col))
                    fresh -=1
        time +=1 
    return time if fresh == 0 else -1 #-1 is the case when not all rotted
    '''
    #bfs intuition no queue
    #minutes = grid marking 
    #if 2 are oranges rotten at start of minute
    #any neighbor = 3 will become rotten in next minute, we don't want to spread in the same minute
    #algo is count fresh oranges -> same as before
    #repeat while fresh > 0 still the same as before
    #set flag = false, since nothing rotted this minute
    #scan every cell
    #if cell is 2 check 4 neighbors
    #for each neighbor that is 1, mark it 3, decrement fresh, set flag = true
    #if flag is false -> no progress -> return -1
    #scan again and convert all 3 to 2 (commit the next bfs layer)
    #increment time
    #when fresh == 0, return time
   




        





  
       