class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        pac_q = deque()
        atl_q = deque()
        directions = [(-1,0), (0,-1), (1,0), (0, 1)]
        p_visited = set()
        a_visited = set()
        for i in range(len(heights)):
            pac_q.append((i,0))
            p_visited.add((i,0))
            atl_q.append((i, len(heights[0])-1))
            a_visited.add((i, len(heights[0])-1))
        
        for j in range(len(heights[0])):
            pac_q.append((0,j))
            p_visited.add((0,j))
            atl_q.append((len(heights)-1, j))
            a_visited.add((len(heights)-1, j))
        
        while pac_q:
            cur = pac_q.popleft()
            r_cur, c_cur = cur[0], cur[1]

            for dx, dy in directions:
                r = r_cur + dx
                c = c_cur + dy

                if r > -1 and c > -1 and r < len(heights) and c < len(heights[0]) and heights[r][c] >= heights[r_cur][c_cur] and (r,c) not in p_visited:
                    pac_q.append((r,c))
                    p_visited.add((r,c))

        res = []
        #print(visited)
        while atl_q:
            cur = atl_q.popleft()
            r_cur, c_cur = cur[0], cur[1]

            for dx, dy in directions:
                r = r_cur + dx
                c = c_cur + dy

                if r > -1 and c > -1 and r < len(heights) and c < len(heights[0]) and heights[r][c] >= heights[r_cur][c_cur] and (r,c) not in a_visited:
                    atl_q.append((r,c))
                    a_visited.add((r,c))

        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if (i,j) in p_visited and (i,j) in a_visited:
                    res.append([i,j])
                
        return res
