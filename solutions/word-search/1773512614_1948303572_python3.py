class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:


        def dfs(i: int, j: int, k: int, v: set):
            
            if k == len(word):
                return True
            if i < 0 or j < 0 or i > len(board)-1 or j > len(board[0])-1:
                return False
            if board[i][j] != word[k]:
                return False
            if (i,j) in v:
                return False
            
            v.add((i,j))

            found = (
            dfs(i+1, j, k+1, v) or
            dfs(i-1, j, k+1, v) or
            dfs(i, j+1, k+1, v) or
            dfs(i, j-1, k+1, v)
            )

            v.remove((i,j))

            return found
                

        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] != word[0]:
                    continue
                if (dfs(i, j, 0, set())):
                    return True
        
        return False

        