class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        

        def dfs(i,j,w,visited):
            if w == len(word):
                return True
            if i >= len(board) or j >= len(board[0]) or i < 0 or j < 0 or (i,j) in visited or board[i][j] != word[w]:
                return False

            visited.add((i,j))   

         
            result = (dfs(i+1,j,w+1,visited) or
            dfs(i,j+1,w+1,visited) or
            dfs(i,j-1,w+1,visited) or
            dfs(i-1,j,w+1,visited))

            visited.remove((i,j))

            return result
           
        
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] != word[0]:
                    continue
                if dfs(i,j,0, set()) == True:
                    return True
        
        return False
       