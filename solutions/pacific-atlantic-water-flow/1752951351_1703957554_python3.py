class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        p = set()
        a = set()
        queue = deque()
        for i in range(len(heights)):
            queue.append((i,0))
            p.add((i,0))
        for j in range(len(heights[0])):
            queue.append((0,j))
            p.add((0,j))
        
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        

        while queue:

            r,c = queue.popleft()
            
            

            for dx, dy in directions:
                nr = r + dx
                nc = c + dy

                if nr >= 0 and nc >= 0 and nr < len(heights) and nc < len(heights[0]):
                    if heights[nr][nc] >= heights[r][c] and (nr,nc) not in p:
                        p.add((nr,nc))
                        queue.append((nr,nc))
        

        for i in range(len(heights)):
            queue.append((i,len(heights[0])-1))
            a.add((i,len(heights[0])-1))
        for j in range(len(heights[0])):
            queue.append((len(heights)-1,j))
            a.add((len(heights)-1,j))

        res = []
        while queue:

            r,c = queue.popleft()
            
            

            for dx, dy in directions:
                nr = r + dx
                nc = c + dy

                if nr >= 0 and nc >= 0 and nr < len(heights) and nc < len(heights[0]):
                    if heights[nr][nc] >= heights[r][c] and (nr,nc) not in a:
                        queue.append((nr,nc))  
                        a.add((nr,nc))     
        

        for r,c in p:
            if (r,c) in a:
                res.append([r,c])
        return res
        
                
                



 
            
            


            
            
        