class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        queue = deque()
        for i in range(len(board)):
            for j in range(len(board[0])):
                if i == 0 or j == 0 or i == len(board)-1 or j == len(board[i])-1:
                    if board[i][j] == 'O':
                        queue.append((i,j))

        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        while queue:
            r, c = queue.popleft()
            board[r][c] = 'E'

            for dx, dy in directions:

                nr = r + dx
                nc = c + dy
                
                if nr >= 0 and nc >= 0 and nr < len(board) and nc < len(board[0]):
                    if board[nr][nc] == 'O':
                        queue.append((nr,nc))
                        
        

        #print(visited)
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                if board[i][j] == 'E':
                    board[i][j] = 'O'
                    
        