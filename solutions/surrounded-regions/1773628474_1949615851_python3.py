class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        q = deque()
        directions = [(-1,0), (0,-1), (1,0), (0, 1)]
        for i in range(len(board)):
            if board[i][0] == 'O':
                q.append((i,0))
            if board[i][len(board[0])-1] == 'O':
                q.append((i,len(board[0])-1))
        for j in range(len(board[0])):
            if board[0][j] == 'O':
                q.append((0,j))
            if board[len(board)-1][j] == 'O':
                q.append((len(board)-1,j))
        
        visited = set()
        while q:

            cur = q.popleft()
            r_cur, c_cur = cur[0], cur[1]
            board[r_cur][c_cur] = 'C'
            visited.add((r_cur, c_cur))
            
            for dx, dy in directions:
                r = r_cur + dx
                c = c_cur + dy

                if r > -1 and c > -1 and r < len(board) and c < len(board[0]) and (r,c) not in visited and board[r][c] == 'O':
                    q.append((r,c))
        
        #print(board)
            
        for i in range(len(board)):
            for j in range(len(board[0])):
                #print(board[i][j])
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == 'C':
                    board[i][j] = 'O'
            
        
        
        